# Este es el código de referencia de Python que está fallando.
# El objetivo es replicar su lógica en Node.js para depurar el problema.

import os
import httpx
import asyncio
import logging
from typing import Dict, Any, Optional

# --- Configuración (equivalente en el script de Python) ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

POCKETBASE_URL = os.getenv('POCKETBASE_URL', 'http://pocketbase:8090')
PB_ADMIN_EMAIL = os.getenv('POCKETBASE_ADMIN_EMAIL', 'elprofesorverdad@gmail.com')
PB_ADMIN_PASSWORD = os.getenv('POCKETBASE_ADMIN_PASSWORD', 'Copa007copa.')
POCKETBASE_COLLECTION = 'knowledge_base_mirror'


# --- Función de Autenticación (La que falla con 404) ---

async def get_pocketbase_auth_token(client: httpx.AsyncClient) -> Optional[str]:
    """
    Intenta autenticarse con PocketBase como administrador.
    """
    if not PB_ADMIN_EMAIL or not PB_ADMIN_PASSWORD:
        logging.info("No se proporcionaron credenciales de administrador.")
        return None
    
    auth_url = f"{POCKETBASE_URL}/api/admins/auth-with-password"
    auth_payload = {
        "identity": PB_ADMIN_EMAIL,
        "password": PB_ADMIN_PASSWORD,
    }
    
    try:
        logging.info(f"Python: Intentando POST a {auth_url} con payload: {auth_payload}")
        response = await client.post(auth_url, json=auth_payload)
        # ESTA ES LA LÍNEA QUE LANZA UN ERROR HTTP 404
        response.raise_for_status() 
        token = response.json().get('token')
        logging.info("Python: Autenticación exitosa.")
        return token
    except httpx.HTTPStatusError as e:
        logging.error(f"Python: Error de autenticación: {e.response.status_code} - {e.response.text}")
    except httpx.RequestError as e:
        logging.error(f"Python: Error de red durante la autenticación: {e}")
    return None


# --- Función de UPSERT (Referencia para la Tarea 2 del script de Node.js) ---

async def upsert_to_pocketbase(client: httpx.AsyncClient, anchor_uuid: str, payload: Dict[str, Any]) -> Optional[str]:
    """
    Realiza un UPSERT en PocketBase.
    """
    api_url = f"{POCKETBASE_URL}/api/collections/{POCKETBASE_COLLECTION}/records"
    
    try:
        # 1. Buscar si el registro ya existe
        filter_param = f"(anchor_uuid='{anchor_uuid}')"
        logging.info(f"Python: Buscando registro con filtro: {filter_param}")
        search_response = await client.get(api_url, params={'filter': filter_param})
        search_response.raise_for_status()
        search_data = search_response.json()

        if search_data.get('items'):
            # 2a. Si existe, actualizar (PATCH)
            record_id = search_data['items'][0]['id']
            logging.info(f"Python: Registro encontrado ({record_id}). Actualizando...")
            update_response = await client.patch(f"{api_url}/{record_id}", json=payload)
            update_response.raise_for_status()
            logging.info("Python: Registro actualizado.")
            return record_id
        else:
            # 2b. Si no existe, crear (POST)
            logging.info("Python: Registro no encontrado. Creando...")
            full_payload = payload.copy()
            full_payload['anchor_uuid'] = anchor_uuid
            create_response = await client.post(api_url, json=full_payload)
            create_response.raise_for_status()
            record_id = create_response.json()['id']
            logging.info(f"Python: Registro creado ({record_id}).")
            return record_id

    except httpx.HTTPStatusError as e:
        logging.error(f"Python: Error en UPSERT: {e.response.status_code} - {e.response.text}")
    except Exception as e:
        logging.error(f"Python: Error inesperado en UPSERT: {e}")
        
    return None

# NOTA: El resto del script y el flujo de ejecución no son relevantes para la prueba de Node.js.
# El foco está en replicar la lógica de get_pocketbase_auth_token y upsert_to_pocketbase.
