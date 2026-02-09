import asyncio
import sys
import os

# Añadir el directorio padre al path para poder importar los handlers
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# La función get_latest_pocketbase_record ahora puede ser síncrona o asíncrona.
# La mantenemos en un main asíncrono para coherencia con otras pruebas.
from pocketbase_handler import get_latest_pocketbase_record

async def main():
    print("INICIANDO PRUEBA DE CONEXIÓN A POCKETBASE (CON SDK)...")
    # A pesar de que el SDK es síncrono, envolvemos la llamada en una función async
    # para mantener la consistencia del framework de pruebas.
    record = await get_latest_pocketbase_record()
    
    if record and record['id'] != 'static_test_id_001':
        print("\nPRUEBA DE POCKETBASE: ÉXITO. Se pudo obtener un registro real.")
        print(f"  ID: {record['id']}")
        print(f"  Contenido: {record['content'][:100]}...")
        return True
    elif record:
        print("\nPRUEBA DE POCKETBASE: PENDIENTE. La conexión falló y se usó el modo de contingencia.")
        return False
    else:
        print("\nPRUEBA DE POCKETBASE: FALLO. No se pudo obtener ningún registro.")
        return False

if __name__ == "__main__":
    asyncio.run(main())