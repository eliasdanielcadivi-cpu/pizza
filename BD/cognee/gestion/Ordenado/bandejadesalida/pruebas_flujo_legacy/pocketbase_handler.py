from pocketbase import PocketBase
from pocketbase.utils import ClientResponseError
import os

POCKETBASE_URL = os.getenv("POCKETBASE_URL", "http://127.0.0.1:8090")
PB_ADMIN_EMAIL = os.getenv("PB_ADMIN_EMAIL", "admin@pizzaproject.local")
PB_ADMIN_PASSWORD = os.getenv("PB_ADMIN_PASSWORD", "SuperSecurePassword123!")
POCKETBASE_COLLECTION = os.getenv("POCKETBASE_COLLECTION", "system_knowledge")

async def get_latest_pocketbase_record() -> dict | None:
    """Obtiene el último registro de la colección de PocketBase usando el SDK de Python."""
    print(f"CONECTANDO A POCKETBASE (vía SDK): Obteniendo último registro de '{POCKETBASE_COLLECTION}'...")
    try:
        client = PocketBase(POCKETBASE_URL)
        
        # 1. Autenticar como admin
        print("  - Autenticando como administrador de PocketBase...")
        admin_data = client.admins.auth_with_password(PB_ADMIN_EMAIL, PB_ADMIN_PASSWORD)
        print("  - Autenticación exitosa.")

        # 2. Obtener el último registro
        # El SDK de Python no es async por defecto, usaremos los métodos síncronos
        record = client.collection(POCKETBASE_COLLECTION).get_list()

        if record and record.items:
            item = record.items[0]
            print(f"  - ÉXITO: Registro encontrado (ID: {item.id})")
            return {"id": item.id, "content": getattr(item, 'raw_content', '')}
        else:
            print("  - ADVERTENCIA: No se encontraron registros en la colección.")
            # Intentar usar el modo de contingencia
            return await get_contingency_record()

    except ClientResponseError as e:
        print(f"  - ERROR DE CLIENTE POCKETBASE (SDK): {e}")
        print("  - MODO DE CONTINGENCIA: Usando texto de prueba estático.")
        return await get_contingency_record()
    except Exception as e:
        print(f"  - ERROR INESPERADO (SDK): {e}")
        print("  - MODO DE CONTINGENCIA: Usando texto de prueba estático.")
        return await get_contingency_record()

async def get_contingency_record():
    """Devuelve un registro estático en caso de fallo."""
    return {
        "id": "static_test_id_001",
        "content": "La Pizzería de Daniel en el Proyecto Pizza es famosa por su Pizza Margarita, que contiene Queso Mozzarella fresco y albahaca. Este establecimiento es un pilar fundamental de la arquitectura de microservicios."
    }

if __name__ == "__main__":
    # El SDK de Python es síncrono, por lo que adaptamos la prueba
    # y la función principal no necesita ser async si solo usamos el SDK
    
    def test_run_sync():
        print("Ejecutando prueba síncrona del pocketbase_handler...")
        client = PocketBase(POCKETBASE_URL)
        try:
            admin_data = client.admins.auth_with_password(PB_ADMIN_EMAIL, PB_ADMIN_PASSWORD)
            print("Autenticación exitosa en la prueba.")
            
            record_list = client.collection(POCKETBASE_COLLECTION).get_list(1, 1, {"sort": "-created"})
            
            if record_list.items:
                record = record_list.items[0]
                print(f"Registro obtenido: ID={record.id}, Contenido='{record.raw_content[:50]}...'")
            else:
                print("No se encontraron registros.")
        except ClientResponseError as e:
            print(f"Error en la prueba: {e}")
            print(f"Respuesta del servidor: {e.data}")
            
    test_run_sync()