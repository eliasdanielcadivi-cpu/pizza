import asyncio
import sys
import os

# Añadir el directorio padre al path para poder importar los handlers
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from redis_handler import test_redis_connection

async def main():
    print("INICIANDO PRUEBA DE CONEXIÓN A REDIS...")
    success = await test_redis_connection()
    if success:
        print("\nPRUEBA DE REDIS: ÉXITO. Conexión y operación básica exitosa.")
        return True
    else:
        print("\nPRUEBA DE REDIS: FALLO. No se pudo conectar o realizar la operación básica.")
        return False

if __name__ == "__main__":
    asyncio.run(main())
