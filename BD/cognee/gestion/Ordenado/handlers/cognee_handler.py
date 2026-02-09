import os
import asyncio
import cognee
from cognee.modules.search.types import SearchType
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env.cognee.local
load_dotenv(os.path.join(os.path.dirname(__file__), '..', 'configs', '.env.cognee.local'))

# Las configuraciones de Cognee se leerán directamente de las variables de entorno
# No necesitamos establecer os.environ explícitamente aquí si ya lo hicimos en .env y load_dotenv()

async def process_with_cognee_generative(contents: list[str], embeddings: list[list[float]] | None = None):
    """
    Procesa una lista de textos con Cognee para la cognificación generativa (grafo).
    Puede recibir embeddings pre-generados o generarlos internamente si es el proveedor configurado.
    """
    print("\nPROCESANDO CON COGNEE (Generativo: Ollama + BAML)...")
    
    # Log de configuración actual (para depuración)
    print(f"  - Configuración Cognee (leída de variables de entorno):")
    print(f"    - LLM_PROVIDER: {os.getenv('LLM_PROVIDER')}")
    print(f"    - LLM_MODEL: {os.getenv('LLM_MODEL')}")
    print(f"    - LLM_ENDPOINT: {os.getenv('LLM_ENDPOINT')}")
    print(f"    - LLM_API_KEY: {os.getenv('LLM_API_KEY')}") # Agregado para depuración
    print(f"    - EMBEDDING_PROVIDER: {os.getenv('EMBEDDING_PROVIDER')} (usado por cognee.add)")
    print(f"    - EMBEDDING_MODEL: {os.getenv('EMBEDDING_MODEL')} (usado por cognee.add)")
    print(f"    - EMBEDDING_ENDPOINT: {os.getenv('EMBEDDING_ENDPOINT')} (usado por cognee.add)")
    print(f"    - EMBEDDING_DIMENSIONS: {os.getenv('EMBEDDING_DIMENSIONS')} (usado por cognee.add)")
    print(f"    - STRUCTURED_OUTPUT_FRAMEWORK: {os.getenv('STRUCTURED_OUTPUT_FRAMEWORK')}")
    print(f"    - VECTOR_DB_PROVIDER: {os.getenv('GRAPH_DB_PROVIDER')}")
    print(f"    - VECTOR_DB_URL: {os.getenv('GRAPH_DB_URL')}")
    print(f"    - CACHE_TYPE: {os.getenv('CACHE_TYPE')}")
    print(f"    - CACHE_URI: {os.getenv('CACHE_URI')}")
    
    # HUGGINGFACE_TOKENIZER y HUGGINGFACE_TOKEN ahora vienen del .env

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
        # Valores dummy para HUGGINGFACE_TOKENIZER para pasar la validación
        os.environ["HUGGINGFACE_TOKENIZER"] = "bert-base-uncased"
        os.environ["HUGGINGFACE_TOKEN"] = "hf_dummy_token_123456789"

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