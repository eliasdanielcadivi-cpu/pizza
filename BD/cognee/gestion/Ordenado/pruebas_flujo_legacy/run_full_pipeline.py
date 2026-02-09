import asyncio
import os
import sys

# Añadir el directorio actual al path para poder importar los handlers
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from pocketbase_handler import get_latest_pocketbase_record
from cognee_handler import process_with_cognee_embeddings_only
from qdrant_handler import register_graph_in_qdrant
from redis_handler import test_redis_connection

async def main():
    """
    Ejecuta el pipeline de validación modificado: PocketBase -> Cognee (Embeddings) -> Qdrant.
    """
    print("--- INICIANDO PIPELINE DE VALIDACIÓN (MODO EMBEDDINGS) ---")
    
    # --- Fase 1: Probar Conexiones Básicas ---
    print("\n[FASE 1: Verificación de Conectividad]")
    if not await test_redis_connection():
        print("ERROR CRÍTICO: No se pudo conectar a Redis. Abortando.")
        return

    # --- Fase 2: Obtener Datos de PocketBase ---
    print("\n[FASE 2: Extracción de Datos]")
    record = await get_latest_pocketbase_record()
    if not record or not record.get("content"):
        print("ERROR CRÍTICO: No se pudo obtener contenido de PocketBase. Abortando.")
        return
    print("  ✅ Datos extraídos de PocketBase exitosamente.")

    # --- Fase 3: Procesar Embeddings con Cognee ---
    print("\n[FASE 3: Procesamiento de Embeddings]")
    data_points_result = None
    try:
        data_points_result = await process_with_cognee_embeddings_only(record["content"])
        if not data_points_result:
            print("ERROR CRÍTICO: El procesamiento de embeddings de Cognee no devolvió resultados. Abortando.")
            return
        print("  ✅ Procesamiento de embeddings con Cognee completado.")
    except Exception as e:
        print(f"ERROR CRÍTICO: Fallo en la fase de procesamiento de embeddings de Cognee: {e}")
        return

    # --- Fase 4: Registrar en Qdrant ---
    print("\n[FASE 4: Almacenamiento en Memoria Vectorial]")
    if not await register_graph_in_qdrant(data_points_result):
        print("ERROR CRÍTICO: No se pudo registrar los data points en Qdrant. Abortando.")
        return
    print("  ✅ Data points registrados en Qdrant exitosamente.")

    print("\n--- PIPELINE DE VALIDACIÓN (MODO EMBEDDINGS) FINALIZADO CON ÉXITO ---")


if __name__ == "__main__":
    asyncio.run(main())
