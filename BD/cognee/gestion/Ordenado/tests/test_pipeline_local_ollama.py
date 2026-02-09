import asyncio
import os
import sys
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env.cognee.local
load_dotenv(os.path.join(os.path.dirname(__file__), '..', 'configs', '.env.cognee.local'))

# Añadir el directorio padre al path para poder importar los handlers
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'handlers')))

# Importar handlers
from pocketbase_handler import get_knowledge_records
from cognee_handler import process_with_cognee_generative
from qdrant_handler import register_graph_in_qdrant
from redis_handler import test_redis_connection # Para verificación básica

async def test_pipeline_local_ollama():
    """
    Pipeline completo: PocketBase -> Cognee (local: Ollama+BAML+FastEmbed) -> Qdrant
    """
    print("\n--- INICIANDO PIPELINE COGNITIVO LOCAL COMPLETO (Ollama) ---")
    print(f"Configuración LLM_MODEL: {os.getenv('LLM_MODEL')}")
    print(f"Configuración EMBEDDING_MODEL: {os.getenv('EMBEDDING_MODEL')}")
    print(f"Configuración STRUCTURED_OUTPUT_FRAMEWORK: {os.getenv('STRUCTURED_OUTPUT_FRAMEWORK')}")

    # --- FASE 1: Verificación de Conectividad Básica (Redis) ---
    print("\n[FASE 1: Verificación de Conectividad a Redis]")
    if not await test_redis_connection():
        print("!!! ERROR CRÍTICO: Fallo en la conexión a Redis. Abortando. !!!")
        return False
    print("  ✅ Conexión a Redis exitosa.")

    # --- FASE 2: Extracción de Datos de PocketBase ---
    print("\n[FASE 2: Extracción de Datos de PocketBase]")
    knowledge_texts = await get_knowledge_records()
    if not knowledge_texts:
        print("!!! ERROR CRÍTICO: No se pudieron obtener registros de conocimiento de PocketBase. Abortando. !!!")
        return False
    print(f"  ✅ {len(knowledge_texts)} registros de conocimiento obtenidos de PocketBase.")

    # --- FASE 3: Procesamiento Cognitivo con Cognee (Local) ---
    print("\n[FASE 3: Procesamiento Cognitivo Local con Cognee]")
    grafo_o_data_points = None
    try:
        grafo_o_data_points = await process_with_cognee_generative(knowledge_texts)
        if not grafo_o_data_points:
            print("!!! ERROR CRÍTICO: Cognee no devolvió resultados procesados. Abortando. !!!")
            return False
        print("  ✅ Procesamiento de Cognee local completado.")
    except Exception as e:
        print(f"!!! ERROR CRÍTICO: Fallo durante el procesamiento con Cognee local: {e} !!!")
        return False

    # --- FASE 4: Almacenamiento en Qdrant ---
    print("\n[FASE 4: Almacenamiento en Qdrant]")
    if not await register_graph_in_qdrant(grafo_o_data_points):
        print("!!! ERROR CRÍTICO: Fallo al registrar los resultados en Qdrant. Abortando. !!!")
        return False
    print("  ✅ Resultados almacenados en Qdrant exitosamente.")

    print("\n--- PIPELINE COGNITIVO LOCAL COMPLETO FINALIZADO CON ÉXITO ---")
    return True

if __name__ == "__main__":
    asyncio.run(test_pipeline_local_ollama())
