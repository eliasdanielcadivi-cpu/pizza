import os
import cognee
from cognee.modules.search.types import SearchType
import litellm

COGNEE_DATASET_NAME = os.getenv("COGNEE_DATASET_NAME", "pocketbase_knowledge_sync")

async def process_with_cognee_embeddings_only(content: str):
    """
    Procesa el contenido dado con Cognee, pero solo para generar embeddings,
    saltándose la cognificación de grafos que depende del LLM externo.
    """
    print("\nPROCESANDO CON COGNEE (SOLO EMBEDDINGS LOCALES)...")
    try:
        # Forzar a Cognee a usar un modelo de embedding local
        os.environ["EMBEDDING_MODEL_NAME"] = "all-MiniLM-L6-v2"
        print(f"  - Modelo de embedding forzado a: {os.environ['EMBEDDING_MODEL_NAME']}")

        # Limpieza para una ejecución limpia
        await cognee.prune.prune_data()
        print(f"  - Dataset '{COGNEE_DATASET_NAME}' purgado.")

        # Añadir contenido. El proceso 'add' se encarga del chunking y embedding.
        print(f"  - Añadiendo y generando embeddings para el contenido...")
        await cognee.add(content, COGNEE_DATASET_NAME)
        print("  - Embeddings generados y almacenados en la base de datos local de Cognee.")

        # Simular una recuperación para obtener los data points con sus vectores
        # Esta es una forma de acceder a los datos procesados sin 'cognify'
        print("  - Recuperando data points con embeddings...")
        
        # Usamos una búsqueda semántica simple para recuperar los chunks procesados.
        # La consulta es el propio contenido para asegurar que recuperamos los chunks relevantes.
        search_results = await cognee.search(
            query_text=content,
            query_type=SearchType.SEMANTIC, # Búsqueda por similitud vectorial
            dataset_name=COGNEE_DATASET_NAME,
        )
        
        if not search_results:
            raise ValueError("Cognee no devolvió ningún resultado de búsqueda después de 'add'.")

        # Convertir los resultados en un formato similar al de 'grafo_resultante' para compatibilidad
        class MockNode:
            def __init__(self, data_point):
                self.node_id = data_point.id
                self._label = data_point.get_text() # Usar el texto como etiqueta
                self.metadata = data_point.metadata or {}
                self.vector = data_point.vector
                self.relationships = [] # No hay relaciones en este modo

            def get_label(self):
                return self._label

        class MockGraphResult:
            def __init__(self, nodes):
                self.graph_nodes = nodes
        
        mock_nodes = [MockNode(result) for result in search_results]
        
        print(f"\n--- {len(mock_nodes)} Data Points con Embeddings Recuperados ---")
        for node in mock_nodes[:3]: # Mostrar solo los primeros 3 para brevedad
            print(f"  - NODO (DataPoint): {node.node_id} | Vector (primeros 5): {node.vector[:5]}...")

        return MockGraphResult(mock_nodes)

    except Exception as e:
        print(f"  - ERROR DURANTE EL PROCESAMIENTO DE EMBEDDINGS DE COGNEE: {e}")
        raise

# Mantener la función original para referencia, pero no se usará en el pipeline modificado.
async def process_with_cognee(content: str):
    raise NotImplementedError("La función 'process_with_cognee' está desactivada debido a bloqueos del LLM.")