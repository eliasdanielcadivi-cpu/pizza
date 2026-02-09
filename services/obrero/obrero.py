
import os
import sys
import json
import logging
import httpx
import asyncio
from typing import Dict, Any, Optional, List, Callable, Awaitable
from uuid import uuid5, NAMESPACE_DNS
from functools import wraps

# --- Configuración Inicial ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Cargar URLs y credenciales desde variables de entorno con valores predeterminados seguros
POCKETBASE_URL = os.getenv('POCKETBASE_URL', 'http://pocketbase:8090')
VECTOR_FACTORY_URL = os.getenv('VECTOR_FACTORY_URL', 'http://vector-factory:8001/vectorize')
QDRANT_URL = os.getenv('QDRANT_URL', 'http://qdrant:6333')
QDRANT_COLLECTION = os.getenv('QDRANT_COLLECTION', 'pizza_vectors_v7')
POCKETBASE_COLLECTION = os.getenv('POCKETBASE_COLLECTION', 'knowledge_base_mirror')
PB_ADMIN_EMAIL = os.getenv('POCKETBASE_ADMIN_EMAIL')
PB_ADMIN_PASSWORD = os.getenv('POCKETBASE_ADMIN_PASSWORD')

# --- Decorador de reintentos ---
def retry(max_retries: int = 5, initial_delay: float = 1.0, backoff_factor: float = 2.0):
    def decorator(func: Callable[..., Awaitable[Any]]):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            delay = initial_delay
            for i in range(max_retries):
                try:
                    return await func(*args, **kwargs)
                except (httpx.RequestError, httpx.HTTPStatusError) as e:
                    logging.warning(f"Intento {i+1}/{max_retries} fallido para {func.__name__}: {e}. Reintentando en {delay:.2f} segundos...")
                    await asyncio.sleep(delay)
                    delay *= backoff_factor
            logging.error(f"Todos los {max_retries} intentos para {func.__name__} fallaron.")
            return None
        return wrapper
    return decorator

# --- Funciones de Interacción con Servicios ---

@retry(max_retries=10, initial_delay=0.5) # Aumentar reintentos para autenticación
async def get_pocketbase_auth_token(client: httpx.AsyncClient) -> Optional[str]:
    """
    Se autentica con PocketBase como administrador y devuelve un token de autorización.
    """
    if not PB_ADMIN_EMAIL or not PB_ADMIN_PASSWORD:
        logging.info("No se proporcionaron credenciales de administrador de PocketBase. Procediendo sin autenticación.")
        return None
    
    auth_url = f"{POCKETBASE_URL}/api/admins/auth-with-password"
    auth_payload = {
        "identity": PB_ADMIN_EMAIL,
        "password": PB_ADMIN_PASSWORD,
    }
    
    try:
        logging.info(f"Autenticando con PocketBase como admin: {PB_ADMIN_EMAIL}")
        response = await client.post(auth_url, json=auth_payload)
        response.raise_for_status()
        token = response.json().get('token')
        if token:
            logging.info("Autenticación con PocketBase exitosa. Token obtenido.")
            return token
        else:
            logging.warning("La autenticación con PocketBase pareció exitosa pero no se recibió token.")
            return None
    except httpx.HTTPStatusError as e:
        logging.error(f"Error de autenticación con PocketBase: {e.response.status_code} - {e.response.text}")
    except httpx.RequestError as e:
        logging.error(f"Error de red durante la autenticación con PocketBase: {e}")
    return None

@retry(max_retries=5, initial_delay=1.0)
async def upsert_to_pocketbase(client: httpx.AsyncClient, anchor_uuid: str, payload: Dict[str, Any]) -> Optional[str]:
    """
    Realiza un UPSERT en PocketBase. Busca por anchor_uuid, si existe actualiza (PATCH), si no, crea (POST).
    """
    api_url = f"{POCKETBASE_URL}/api/collections/{POCKETBASE_COLLECTION}/records"
    
    try:
        # 1. Buscar si el registro ya existe usando el anchor_uuid como filtro
        search_response = await client.get(api_url, params={{'filter': f"(anchor_uuid='{anchor_uuid}')"}})
        
        if search_response.status_code == 200:
            search_data = search_response.json()
            # Asegurar que el payload incluya el anchor_uuid para la creación
            full_payload = payload.copy()
            full_payload['anchor_uuid'] = anchor_uuid

            if search_data.get('items'):
                # --- UPDATE (PATCH) ---
                record_id = search_data['items'][0]['id']
                logging.info(f"Registro encontrado con ID: {record_id}. Actualizando...")
                update_response = await client.patch(f"{api_url}/{record_id}", json=payload)
                update_response.raise_for_status()
                logging.info(f"PocketBase: Registro {record_id} actualizado con éxito.")
                return record_id
            else:
                # --- CREATE (POST) ---
                logging.info("Registro no encontrado. Creando nuevo registro...")
                create_response = await client.post(api_url, json=full_payload)
                create_response.raise_for_status()
                record_id = create_response.json()['id']
                logging.info(f"PocketBase: Nuevo registro creado con ID: {record_id}.")
                return record_id
        else:
            search_response.raise_for_status()

    except httpx.HTTPStatusError as e:
        logging.error(f"Error de estado HTTP interactuando con PocketBase: {e.response.status_code} - {e.response.text}")
    except httpx.RequestError as e:
        logging.error(f"Error de red interactuando con PocketBase: {e}")
    except Exception as e:
        logging.error(f"Error inesperado durante el UPSERT a PocketBase: {e}")
        
    return None

async def get_vector(client: httpx.AsyncClient, payload: Dict[str, Any]) -> Optional[List[float]]:
    """
    Envía el payload de texto al servicio vector-factory para obtener su embedding.
    """
    # El servidor de embeddings espera un objeto con un campo "text" o campos específicos.
    # Aquí asumimos que el payload puede ser un diccionario de campos a concatenar.
    # Por simplicidad, lo convertimos a una cadena JSON, el servidor sabrá interpretarlo.
    text_to_vectorize = " ".join(filter(None, [str(v) for v in payload.values()]))

    try:
        logging.info(f"Enviando texto a vector-factory para embedding: \"{text_to_vectorize[:100]}...\"")
        response = await client.post(VECTOR_FACTORY_URL, json={{'text': text_to_vectorize}}, timeout=30.0)
        response.raise_for_status()
        vector = response.json().get('vector')
        if vector:
            logging.info(f"Vector recibido de vector-factory (dim: {len(vector)}).")
            return vector
        else:
            logging.error("La respuesta de vector-factory no contiene un 'vector'.")
            return None
    except httpx.HTTPStatusError as e:
        logging.error(f"Error de estado HTTP obteniendo vector: {e.response.status_code} - {e.response.text}")
    except httpx.RequestError as e:
        logging.error(f"Error de red obteniendo vector: {e}")
    except Exception as e:
        logging.error(f"Error inesperado al obtener vector: {e}")
        
    return None

async def upsert_to_qdrant(client: httpx.AsyncClient, point_id: str, vector: List[float], payload: Dict[str, Any]):
    """
    Realiza un UPSERT de un punto (vector + payload) en Qdrant.
    """
    api_url = f"{QDRANT_URL}/collections/{QDRANT_COLLECTION}/points"
    
    # Qdrant espera el ID como un UUID válido si la colección se configuró así.
    # Aquí generamos un UUID determinista desde el anchor_uuid para consistencia.
    qdrant_id = str(uuid5(NAMESPACE_DNS, point_id))

    qdrant_payload = {{
        "points": [
            {{
                "id": qdrant_id,
                "vector": vector,
                "payload": payload
            }}
        ]
    }}
    
    try:
        logging.info(f"Haciendo UPSERT a Qdrant con ID de punto: {qdrant_id}")
        response = await client.put(api_url, json=qdrant_payload, params={{'wait': 'true'}}, timeout=20.0)
        response.raise_for_status()
        result = response.json().get('result', {{}})
        if result.get('status') == 'completed':
            logging.info("Qdrant: UPSERT completado con éxito.")
        else:
            logging.warning(f"Qdrant: UPSERT finalizado con estado: {result.get('status')}")
            
    except httpx.HTTPStatusError as e:
        logging.error(f"Error de estado HTTP en UPSERT a Qdrant: {e.response.status_code} - {e.response.text}")
    except httpx.RequestError as e:
        logging.error(f"Error de red en UPSERT a Qdrant: {e}")
    except Exception as e:
        logging.error(f"Error inesperado durante el UPSERT a Qdrant: {e}")


# --- Orquestador Principal ---

async def main():
    """
    Función principal que lee el JSON V7 de stdin y orquesta el flujo de trabajo.
    """
    logging.info("Obrero iniciado. Esperando JSON V7 desde stdin...")
    
    try:
        input_data = json.load(sys.stdin)
        logging.info("JSON V7 recibido y parseado correctamente.")
    except json.JSONDecodeError:
        logging.error("Error: La entrada no es un JSON válido.")
        sys.exit(1)
    
    # Extraer datos según la estructura del "Json de Acero V7"
    structural_body = input_data.get('structural_body')
    if not structural_body:
        logging.error("Error: El JSON de entrada no contiene 'structural_body'.")
        sys.exit(1)
        
    anchor_uuid = structural_body.get('anchor_uuid')
    payload = structural_body.get('payload')
    
    if not all([anchor_uuid, payload]):
        logging.error("Error: 'anchor_uuid' o 'payload' faltan en 'structural_body'.")
        sys.exit(1)

    # Iniciar cliente HTTP asíncrono para manejar la autenticación y las solicitudes
    async with httpx.AsyncClient() as client:
        # Intentar obtener el token de autenticación
        auth_token = await get_pocketbase_auth_token(client)
        
        # Preparar headers para PocketBase
        pb_headers = {}
        if auth_token:
            pb_headers['Authorization'] = f"Admin {auth_token}"
        
        # Usar un cliente diferente para PocketBase si se requiere autenticación,
        # o el mismo cliente si no. Esto es para no enviar headers de auth a Qdrant/VectorFactory
        pb_client = httpx.AsyncClient(headers=pb_headers) if auth_token else client

        try:
            # 1. UPSERT en PocketBase
            record_id = await upsert_to_pocketbase(pb_client, anchor_uuid, payload)
            
            if record_id:
                # 2. Obtener vector si PB tuvo éxito
                # (No se necesita auth para el vector factory interno)
                vector = await get_vector(client, payload)
                
                if vector:
                    # 3. UPSERT en Qdrant si se obtuvo el vector
                    await upsert_to_qdrant(client, anchor_uuid, vector, payload)
        finally:
            if auth_token: # Close the auth_client if it was created separately
                await pb_client.aclose()

    logging.info("Proceso del Obrero finalizado.")


if __name__ == "__main__":
    # nest_asyncio.apply() es útil si se ejecuta en un entorno con un bucle de eventos existente
    try:
        import nest_asyncio
        nest_asyncio.apply()
        logging.info("nest_asyncio aplicado.")
    except ImportError:
        pass
        
    asyncio.run(main())
