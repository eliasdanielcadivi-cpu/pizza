import os
import asyncio
import cognee
from cognee.modules.search.types import SearchType
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env.cognee.local
load_dotenv(os.path.join(os.path.dirname(__file__), '..', 'configs', '.env.cognee.local'))

# No necesitamos importar openrouter_embeddings_handler aquí directamente
# Su uso se gestionará en el test_pipeline_api_embeddings si se inyectan embeddings pre-generados.

# --- SOBRESCRITURA DE CONFIGURACIÓN DE COGNEE EN TIEMPO DE EJECUCIÓN ---
# Esto es CRÍTICO para asegurar que Cognee use la configuración deseada
# y evitar los errores de validación en la inicialización de sus módulos internos.

# Establecer Framework de Salida Estructurada (para evitar LiteLLM)
cognee.config.set_structured_output_framework(os.getenv("STRUCTURED_OUTPUT_FRAMEWORK"))

# Configurar LLM (Ollama)
cognee.config.set_llm_config({
    "llm_provider": os.getenv("LLM_PROVIDER"),
    "llm_model": os.getenv("LLM_MODEL"),
    "llm_endpoint": os.getenv("LLM_ENDPOINT"),
    "llm_api_key": os.getenv("LLM_API_KEY"),
    "llm_api_version": "", # No aplicable para Ollama
    "llm_temperature": 0.0,
    "llm_streaming": False,
    "llm_max_completion_tokens": 4096, # Ajustar según el modelo phi3:mini
})

# Configurar Embeddings (Ollama como proveedor de embeddings)
cognee.config.set_embedding_config({
    "embedding_provider": os.getenv("EMBEDDING_PROVIDER"),
    "embedding_model": os.getenv("EMBEDDING_MODEL"),
    "embedding_endpoint": os.getenv("EMBEDDING_ENDPOINT"),
    "embedding_dimensions": int(os.getenv("EMBEDDING_DIMENSIONS")),
    "embedding_api_key": "", # No necesaria para Ollama embeddings
})

# Configurar Base de Datos Vectorial (Qdrant)
cognee.config.set_vectordb_config({
    "vector_db_provider": os.getenv("GRAPH_DB_PROVIDER"), # En nuestro .env es GRAPH_DB_PROVIDER
    "vector_db_url": os.getenv("GRAPH_DB_URL"),
})

# Configurar Caché (Redis)
cognee.config.set_cache_config({
    "cache_type": os.getenv("CACHE_TYPE"),
    "cache_uri": os.getenv("CACHE_URI"),
})

# Las configuraciones de Cognee se leerán directamente de las variables de entorno
# COGNEE_DATASET_NAME = os.getenv("COGNEE_DATASET_NAME", "pocketbase_knowledge_sync_ordenado")

async def process_with_cognee_generative(contents: list[str], embeddings: list[list[float]] | None = None):
    """
    Procesa una lista de textos con Cognee para la cognificación generativa (grafo).
    Puede recibir embeddings pre-generados o generarlos internamente si es el proveedor configurado.
    """
    print("\nPROCESANDO CON COGNEE (Generativo: Ollama + BAML)...")
    
    # Log de configuración actual (para depuración)
    print(f"  - Configuración Cognee (leída de cognee.config):")
    llm_conf = cognee.config.get_llm_config()
    emb_conf = cognee.config.get_embedding_config()
    vec_conf = cognee.config.get_vectordb_config()
    cache_conf = cognee.config.get_cache_config()

    print(f"    - LLM_PROVIDER: {llm_conf.llm_provider}")
    print(f"    - LLM_MODEL: {llm_conf.llm_model}")
    print(f"    - LLM_ENDPOINT: {llm_conf.llm_endpoint}")
    print(f"    - EMBEDDING_PROVIDER: {emb_conf.embedding_provider}")
    print(f"    - EMBEDDING_MODEL: {emb_conf.embedding_model}")
    print(f"    - EMBEDDING_ENDPOINT: {emb_conf.embedding_endpoint}")
    print(f"    - EMBEDDING_DIMENSIONS: {emb_conf.embedding_dimensions}")
    print(f"    - STRUCTURED_OUTPUT_FRAMEWORK: {cognee.config.get_structured_output_framework()}")
    print(f"    - VECTOR_DB_PROVIDER: {vec_conf.vector_db_provider}")
    print(f"    - VECTOR_DB_URL: {vec_conf.vector_db_url}")
    print(f"    - CACHE_TYPE: {cache_conf.cache_type}")
    print(f"    - CACHE_URI: {cache_conf.cache_uri}")
    
    # HUGGINGFACE_TOKENIZER ya no debería ser un problema con Ollama embeddings

    try:
        # Limpieza para una ejecución limpia (opcional, útil en desarrollo)
        await cognee.prune.prune_data() 
        await cognee.prune.prune_system(metadata=True)
        print(f"  - Dataset y sistema Cognee purgados para una ejecución limpia.")

        # Añadir contenido al dataset de Cognee.
        # Si se proporcionan embeddings, cognee.add los usará.
        # Si embeddings es None, cognee.add los generará usando el EMBEDDING_PROVIDER configurado.
        print(f"  - Añadiendo {len(contents)} ítems al dataset...")
        if embeddings:
            await cognee.add(data=contents, embeddings=embeddings, dataset_name=os.getenv("COGNEE_DATASET_NAME", "default_cognee_dataset"))
            print("  - Contenido y embeddings pre-generados añadidos.")
        else:
            await cognee.add(data=contents, dataset_name=os.getenv("COGNEE_DATASET_NAME", "default_cognee_dataset"))
            print("  - Contenido añadido (embeddings generados internamente según EMBEDDING_PROVIDER).")

        # Cognificar el dataset para construir el grafo. Ollama + BAML se usarán.
        print("  - Cognificando... Construyendo el grafo de conocimiento con Ollama y BAML.")
        grafo_resultante = await cognee.cognify(dataset_name=os.getenv("COGNEE_DATASET_NAME", "default_cognee_dataset"))
        print("  - Cognificación completada.")

        if not grafo_resultante or not grafo_resultante.graph_nodes:
            raise ValueError("Cognee no devolvió ningún grafo después de la cognificación.")

        print("\n--- GRAFO DE CONOCIMIENTO EXTRAÍDO ---")
        for node in grafo_resultante.graph_nodes:
            print(f"  - NODO: {node.node_id} | Label: {node.get_label()} | source_id: {node.metadata.get('source_id')}")
            for edge in node.relationships:
                print(f"    - RELACIÓN: [{edge.relationship_name}] -> {edge.node_id}")
        
        return grafo_resultante

    except Exception as e:
        print(f"\n!!! ERROR CRÍTICO EN COGNEE (Generativo) !!!")
        print(f"Tipo de error: {type(e).__name__}")
        print(f"Mensaje: {e}")
        # Si falla aquí, es probable que Ollama no esté corriendo o BAML falte
        raise e

if __name__ == "__main__":
    # Prueba rápida aislada del handler generativo
    async def test_generative_run():
        # Asegurarse de que las variables de entorno críticas estén configuradas para la prueba
        os.environ["STRUCTURED_OUTPUT_FRAMEWORK"] = "baml"
        os.environ["LLM_PROVIDER"] = "ollama"
        os.environ["LLM_MODEL"] = "phi3:mini"
        os.environ["LLM_ENDPOINT"] = "http://localhost:11434/v1"
        os.environ["LLM_API_KEY"] = "ollama"
        os.environ["EMBEDDING_PROVIDER"] = "ollama"
        os.environ["EMBEDDING_MODEL"] = "nomic-embed-text:latest"
        os.environ["EMBEDDING_ENDPOINT"] = "http://localhost:11434/api/embeddings"
        os.environ["EMBEDDING_DIMENSIONS"] = "768"
        os.environ["GRAPH_DB_PROVIDER"] = "qdrant"
        os.environ["GRAPH_DB_URL"] = "http://localhost:6333"
        os.environ["CACHE_TYPE"] = "redis"
        os.environ["CACHE_URI"] = "redis://localhost:6379"

        test_contents = [
            "La pizza es un plato italiano popular en todo el mundo.",
            "Los ingredientes comunes de la pizza incluyen tomate, queso y albahaca.",
            "La mejor pizza se hace en horno de leña."
        ]
        try:
            # Aquí se ejecutaría con embeddings internos por el proveedor configurado (Ollama)
            grafo = await process_with_cognee_generative(test_contents)
            print(f"\nPrueba de Cognee generativo finalizada: {len(grafo.graph_nodes)} nodos en el grafo.")
        except Exception as e:
            print(f"Error en la prueba de Cognee generativo: {e}")
    asyncio.run(test_generative_run())
