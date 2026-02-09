import httpx
import json

POCKETBASE_URL = "http://localhost:8090"
COLLECTION = "system_knowledge"
ADMIN_EMAIL = "admin@pizzaproject.local"
ADMIN_PASSWORD = "SuperSecurePassword123!"

def main():
    print("Iniciando inyección de datos en PocketBase...")
    try:
        # 1. Autenticar como admin para obtener el token
        auth_response = httpx.post(f"{POCKETBASE_URL}/api/admins/auth-with-password", json={
            "identity": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD,
        })
        auth_response.raise_for_status()
        token = auth_response.json()["token"]
        print("  - Autenticación de admin exitosa.")

        headers = {"Authorization": f"Bearer {token}"}

        # 2. Crear un registro de prueba
        test_data = {
            "module": "ARES-ALPHA-INJECT",
            "topic": "Prueba de Causalidad",
            "raw_content": "La Pizzería de Daniel en el Proyecto Pizza es famosa por su Pizza Margarita, que contiene Queso Mozzarella fresco y albahaca. Este establecimiento es un pilar fundamental de la arquitectura de microservicios.",
            "verified": True,
        }

        create_response = httpx.post(f"{POCKETBASE_URL}/api/collections/{COLLECTION}/records", headers=headers, json=test_data)
        create_response.raise_for_status()
        
        record_id = create_response.json()["id"]
        print(f"  - ÉXITO: Registro de prueba inyectado en '{COLLECTION}' con ID: {record_id}")

    except httpx.HTTPStatusError as e:
        print(f"  - ERROR HTTP: {e.response.status_code} - {e.response.text}")
    except Exception as e:
        print(f"  - ERROR: {e}")

if __name__ == "__main__":
    main()
