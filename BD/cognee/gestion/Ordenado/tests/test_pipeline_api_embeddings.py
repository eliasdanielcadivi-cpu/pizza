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
from cognee_handler import get_hybrid_embeddings, process_with_cognee_generative
from qdrant_handler import register_graph_in_qdrant
from redis_handler import test_redis_connection # Para verificación básica

async def test_pipeline_api_embeddings():
    """
    Pipeline completo: PocketBase -> Cognee (embeddings API remotos) -> Qdrant
    """
    print("\n--- INICIANDO PIPELINE COGNITIVO (EMBEDDINGS VIA API) ---")
    
    # Configurar el proveedor de embeddings para que use la API remota
    os.environ["EMBEDDING_PROVIDER"] = "remote_api" # Un valor no 'fastembed' para que get_hybrid_embeddings lo detecte
    os.environ["EMBEDDING_PROVIDER_REMOTE"] = "custom" # Para que get_hybrid_embeddings active el OpenRouter handler

    print(f"Configuración EMBEDDING_PROVIDER: {os.getenv('EMBEDDING_PROVIDER')} (usará {os.getenv('EMBEDDING_PROVIDER_REMOTE')})")
    print(f"Configuración LLM_MODEL (para cognify): {os.getenv('LLM_MODEL')}")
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

    # --- FASE 3: Generación de Embeddings (Vía API Remota) ---
    print("\n[FASE 3: Generación de Embeddings Vía API Remota]")
    remote_embeddings = None
    try:
        remote_embeddings = await get_hybrid_embeddings(knowledge_texts)
        if not remote_embeddings:
            print("!!! ERROR CRÍTICO: No se pudieron generar embeddings remotos. Abortando. !!!")
            return False
        print(f"  ✅ Embeddings remotos generados exitosamente. {len(remote_embeddings)} embeddings obtenidos.")
    except Exception as e:
        print(f"!!! ERROR CRÍTICO: Fallo durante la generación de embeddings remotos: {e} !!!")
        print("  CAUSA PROBABLE: Problema con la API Key de OpenRouter o el endpoint de embeddings.")
        return False

    # --- FASE 4: Procesamiento Cognitivo con Cognee (Ollama + BAML, con embeddings remotos) ---
    print("\n[FASE 4: Procesamiento Cognitivo con Cognee (Generativo)]")
    grafo_resultante = None
    try:
        # Pasamos los embeddings remotos pre-generados al procesador generativo
        grafo_resultante = await process_with_cognee_generative(knowledge_texts, embeddings=remote_embeddings)
        if not grafo_resultante:
            print("!!! ERROR CRÍTICO: Cognee no devolvió un grafo después del procesamiento generativo. Abortando. !!!")
            return False
        print("  ✅ Procesamiento de Cognee generativo completado (con embeddings remotos).")
    except Exception as e:
        print(f"!!! ERROR CRÍTICO: Fallo durante el procesamiento generativo con Cognee: {e} !!!")
        print("  CAUSA PROBABLE: Ollama no está corriendo o el modelo LLM no está disponible/configurado.")
        return False

    # --- FASE 5: Almacenamiento en Qdrant ---
    print("\n[FASE 5: Almacenamiento en Qdrant]")
    if not await register_graph_in_qdrant(grafo_resultante):
        print("!!! ERROR CRÍTICO: Fallo al registrar los resultados en Qdrant. Abortando. !!!")
        return False
    print("  ✅ Resultados almacenados en Qdrant exitosamente.")

    print("\n--- PIPELINE COGNITIVO (EMBEDDINGS VIA API) FINALIZADO CON ÉXITO ---")
    return True

if __name__ == "__main__":
    asyncio.run(test_pipeline_api_embeddings())
