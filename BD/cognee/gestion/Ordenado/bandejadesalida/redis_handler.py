import os
import redis

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = os.getenv("REDIS_PORT", "6379")
REDIS_DB = os.getenv("REDIS_DB", "0")

async def test_redis_connection():
    """
    Prueba la conexión a Redis y realiza una operación básica.
    """
    print(f"\nCONECTANDO A REDIS EN {REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}...")
    try:
        r = redis.StrictRedis(host=REDIS_HOST, port=int(REDIS_PORT), db=int(REDIS_DB), decode_responses=True)
        r.ping()
        print("  - Conexión a Redis exitosa.")

        # Realizar una operación de prueba
        test_key = "test:connection"
        test_value = "Redis is working!"
        r.set(test_key, test_value)
        retrieved_value = r.get(test_key)

        if retrieved_value == test_value:
            print(f"  - Operación SET/GET en Redis exitosa. Valor recuperado: '{retrieved_value}'")
            r.delete(test_key) # Limpiar clave de prueba
            print("  - Clave de prueba eliminada.")
            return True
        else:
            print(f"  - FALLO: El valor recuperado de Redis no coincide. Esperado: '{test_value}', Obtenido: '{retrieved_value}'")
            return False

    except Exception as e:
        print(f"  - ERROR DE CONEXIÓN/OPERACIÓN EN REDIS: {e}")
        print("    Asegúrate de que el contenedor 'pizza_redis' esté corriendo.")
        return False

if __name__ == "__main__":
    import asyncio
    async def run_test():
        success = await test_redis_connection()
        if success:
            print("\nPrueba de Redis finalizada con éxito.")
        else:
            print("\nPrueba de Redis fallida.")
    asyncio.run(run_test())
