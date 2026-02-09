from pocketbase import PocketBase
from pocketbase.utils import ClientResponseError
import os
import asyncio

# Las configuraciones ahora se cargarán desde el .env.cognee.local
# No las definimos aquí directamente, sino que esperamos que dotenv las establezca.
POCKETBASE_URL = os.getenv("POCKETBASE_URL", "http://localhost:8090")
PB_ADMIN_EMAIL = os.getenv("PB_ADMIN_EMAIL", "admin@pizzaproject.local")
PB_ADMIN_PASSWORD = os.getenv("PB_ADMIN_PASSWORD", "SuperSecurePassword123!")

async def get_knowledge_records(collection_name: str = "system_knowledge") -> list[str]:
    """
    Obtiene todos los registros de la colección especificada de PocketBase
    y devuelve una lista de su contenido 'raw_content'.
    """
    print(f"CONECTANDO A POCKETBASE (vía SDK): Obteniendo todos los registros de '{collection_name}'...")
    try:
        client = PocketBase(POCKETBASE_URL)
        
        # 1. Autenticar como admin
        print("  - Autenticando como administrador de PocketBase...")
        admin_data = client.admins.auth_with_password(PB_ADMIN_EMAIL, PB_ADMIN_PASSWORD)
        print("  - Autenticación exitosa.")

        # 2. Obtener todos los registros de la colección
        # Usamos `get_full_list` para obtener todos los ítems de la colección
        records_list = client.collection(collection_name).get_full_list(
            query_params={"sort": "-created"} # Opcional: ordenar por fecha de creación descendente
        )

        contents = []
        if records_list:
            for item in records_list:
                content = getattr(item, 'raw_content', None)
                if content:
                    contents.append(content)
            print(f"  - ÉXITO: Se obtuvieron {len(contents)} registros de la colección '{collection_name}'.")
            return contents
        else:
            print(f"  - ADVERTENCIA: No se encontraron registros en la colección '{collection_name}'.")
            return [get_contingency_content()] # Devolver contenido de contingencia en una lista

    except ClientResponseError as e:
        print(f"  - ERROR DE CLIENTE POCKETBASE (SDK): {e}")
        print("  - MODO DE CONTINGENCIA: Usando texto de prueba estático.")
        return [get_contingency_content()]
    except Exception as e:
        print(f"  - ERROR INESPERADO (SDK): {e}")
        print("  - MODO DE CONTINGENCIA: Usando texto de prueba estático.")
        return [get_contingency_content()]

def get_contingency_content():
    """Devuelve un contenido estático en caso de fallo."""
    return "La Pizzería de Daniel en el Proyecto Pizza es famosa por su Pizza Margarita, que contiene Queso Mozzarella fresco y albahaca. Este establecimiento es un pilar fundamental de la arquitectura de microservicios."

if __name__ == "__main__":
    from dotenv import load_dotenv
    # Cargar variables de entorno para la prueba aislada del handler
    load_dotenv("/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/configs/.env.cognee.local")

    async def test_run_async():
        print("Ejecutando prueba asíncrona del pocketbase_handler...")
        texts = await get_knowledge_records()
        if texts:
            print(f"\nContenido del primer registro obtenido: {texts[0][:100]}...")
            print(f"Total de registros: {len(texts)}")
        else:
            print("\nNo se pudo obtener ningún registro.")
    asyncio.run(test_run_async())
