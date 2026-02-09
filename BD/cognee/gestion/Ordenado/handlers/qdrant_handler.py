import os
from qdrant_client import QdrantClient, models
import uuid
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env.cognee.local
load_dotenv("/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/configs/.env.cognee.local")

QDRANT_HOST = os.getenv("GRAPH_DB_URL", "http://localhost:6333").replace("http://", "").split(":")[0]
QDRANT_PORT = os.getenv("GRAPH_DB_URL", "http://localhost:6333").replace("http://", "").split(":")[1]
QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME", "cognee_graph_nodes_ordenado")
EMBEDDING_DIMENSIONS = int(os.getenv("EMBEDDING_DIMENSIONS", "384")) # Usar la dimensión del embedding configurada

async def register_graph_in_qdrant(grafo_o_data_points):
    """
    Registra los nodos y relaciones de un grafo (o data points con embeddings) resultante de Cognee en Qdrant.
    Asume que grafo_o_data_points tiene una propiedad .graph_nodes, donde cada nodo
    tiene .node_id, .get_label(), .metadata y .vector.
    """
    print(f"\nCONECTANDO A QDRANT EN {QDRANT_HOST}:{QDRANT_PORT}...")
    try:
        qdrant_client = QdrantClient(host=QDRANT_HOST, port=int(QDRANT_PORT))
        
        # Crear colección si no existe o si las dimensiones no coinciden (para asegurar limpieza)
        try:
            collection_info = qdrant_client.get_collection(collection_name=QDRANT_COLLECTION_NAME)
            if collection_info.config.vectors.size != EMBEDDING_DIMENSIONS:
                print(f"  - Colección '{QDRANT_COLLECTION_NAME}' existe pero con dimensión diferente ({collection_info.config.vectors.size} vs {EMBEDDING_DIMENSIONS}). Recreándola...")
                qdrant_client.recreate_collection(
                    collection_name=QDRANT_COLLECTION_NAME,
                    vectors_config=models.VectorParams(size=EMBEDDING_DIMENSIONS, distance=models.Distance.COSINE),
                    quantization_config=models.ScalarQuantization(
                        scalar=models.ScalarQuantizationConfig(
                            type=models.ScalarType.INT8,
                            quantile=0.99,
                            always_ram=True
                        )
                    )
                )
            else:
                print(f"  - Colección '{QDRANT_COLLECTION_NAME}' ya existe y coincide la dimensión.")
        except Exception: # Colección no existe
            print(f"  - Creando colección '{QDRANT_COLLECTION_NAME}' con Scalar Quantization (int8) y dimensión {EMBEDDING_DIMENSIONS}...")
            qdrant_client.recreate_collection(
                collection_name=QDRANT_COLLECTION_NAME,
                vectors_config=models.VectorParams(size=EMBEDDING_DIMENSIONS, distance=models.Distance.COSINE),
                quantization_config=models.ScalarQuantization(
                    scalar=models.ScalarQuantizationConfig(
                        type=models.ScalarType.INT8,
                        quantile=0.99,
                        always_ram=True
                    )
                )
            )

        # Registrar nodos y relaciones en Qdrant
        print("  - Registrando grafo/data points en Qdrant...")
        puntos_a_registrar = []
        
        # Asegurarse de que grafo_o_data_points sea iterable y contenga objetos esperados
        nodes_to_process = []
        if hasattr(grafo_o_data_points, 'graph_nodes'):
            nodes_to_process = grafo_o_data_points.graph_nodes
        elif isinstance(grafo_o_data_points, list): # Si es una lista directa de data points
            nodes_to_process = grafo_o_data_points
        else:
            raise TypeError("El objeto grafo_o_data_points no tiene el formato esperado (ni .graph_nodes ni es una lista).")


        for node in nodes_to_process:
            # Usar un UUID determinista basado en el node_id o get_label()
            node_identifier = getattr(node, 'node_id', None)
            if not node_identifier and hasattr(node, 'get_label'):
                node_identifier = node.get_label()
            if not node_identifier: # Fallback si no hay ID ni label útil
                node_identifier = str(uuid.uuid4())

            point_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, node_identifier))
            
            # Crear el payload con los metadatos y relaciones
            payload = getattr(node, 'metadata', {}).copy()
            payload["node_label"] = getattr(node, 'get_label', lambda: "unknown")()
            payload["raw_content"] = getattr(node, 'get_text', lambda: None)() # Si es un DataPoint, puede tener get_text()

            relationships_payload = []
            if hasattr(node, 'relationships') and node.relationships:
                for edge in node.relationships:
                    relationships_payload.append({
                        "type": getattr(edge, 'relationship_name', 'unknown_rel_type'),
                        "target_id": str(uuid.uuid5(uuid.NAMESPACE_DNS, getattr(edge, 'node_id', 'unknown_target_id')))
                    })
            if relationships_payload:
                payload["relationships"] = relationships_payload

            # Obtener el vector
            vector_data = getattr(node, 'vector', None)
            if vector_data is None or not isinstance(vector_data, list) or len(vector_data) != EMBEDDING_DIMENSIONS:
                print(f"  - ADVERTENCIA: Nodo '{node_identifier}' no tiene vector válido o con dimensión incorrecta ({len(vector_data) if isinstance(vector_data, list) else 'N/A'} vs {EMBEDDING_DIMENSIONS}). Rellenando con ceros.")
                vector_data = [0.0] * EMBEDDING_DIMENSIONS

            puntos_a_registrar.append(
                models.PointStruct(
                    id=point_id,
                    vector=vector_data,
                    payload=payload
                )
            )

        if puntos_a_registrar:
            qdrant_client.upsert(
                collection_name=QDRANT_COLLECTION_NAME,
                points=puntos_a_registrar,
                wait=True
            )
            print(f"  - REGISTRO EXITOSO: {len(puntos_a_registrar)} nodos/data points registrados en Qdrant.")
        else:
            print("  - ADVERTENCIA: No hay puntos para registrar en Qdrant.")
        
        return True

    except Exception as e:
        print(f"  - ERROR DE CONEXIÓN/REGISTRO EN QDRANT: {type(e).__name__} - {e}")
        print("    Asegúrate de que el contenedor 'pizza_qdrant' esté corriendo.")
        # Aquí se podría disparar la creación del archivo 'errores-de-entrelazamiento.md'
        return False

if __name__ == "__main__":
    import asyncio
    # Mock de grafo resultante para la prueba
    class MockNode:
        def __init__(self, node_id, label, metadata=None, relationships=None, vector=None, text_content=None):
            self.node_id = node_id
            self._label = label
            self.metadata = metadata if metadata is not None else {}
            self.relationships = relationships if relationships is not None else []
            self.vector = vector if vector is not None else ([float(i)/EMBEDDING_DIMENSIONS for i in range(EMBEDDING_DIMENSIONS)]) 
            self._text_content = text_content

        def get_label(self):
            return self._label
        
        def get_text(self):
            return self._text_content

    class MockEdge:
        def __init__(self, relationship_name, node_id):
            self.relationship_name = relationship_name
            self.node_id = node_id

    class MockGraphResult:
        def __init__(self, nodes):
            self.graph_nodes = nodes
    
    mock_nodes = [
        MockNode("uuid1", "Pizza Margherita", {"source_id": "pb123"}, [MockEdge("CONTAINS", "uuid2")], text_content="Texto de Pizza Margherita"),
        MockNode("uuid2", "Mozzarella Cheese", {"source_id": "pb124"}, text_content="Texto de Mozzarella Cheese")
    ]
    mock_grafo = MockGraphResult(mock_nodes) # O simplemente mock_nodes si es una lista directa

    async def test_run():
        success = await register_graph_in_qdrant(mock_grafo)
        if success:
            print("\nPrueba de registro en Qdrant finalizada con éxito (o con error controlado).")
        else:
            print("\nPrueba de registro en Qdrant fallida.")
    asyncio.run(test_run())
