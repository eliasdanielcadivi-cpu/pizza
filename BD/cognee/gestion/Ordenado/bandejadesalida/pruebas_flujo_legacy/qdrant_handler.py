import os
from qdrant_client import QdrantClient, models
import uuid

QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = os.getenv("QDRANT_PORT", "6333")
QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME", "cognee_graph_nodes_real")

async def register_graph_in_qdrant(grafo_resultante):
    """
    Registra los nodos y relaciones de un grafo resultante de Cognee en Qdrant.
    """
    print(f"\nCONECTANDO A QDRANT EN {QDRANT_HOST}:{QDRANT_PORT}...")
    try:
        qdrant_client = QdrantClient(host=QDRANT_HOST, port=int(QDRANT_PORT))
        
        # Crear colección si no existe
        try:
            qdrant_client.get_collection(collection_name=QDRANT_COLLECTION_NAME)
            print(f"  - Colección '{QDRANT_COLLECTION_NAME}' ya existe.")
        except Exception:
            print(f"  - Creando colección '{QDRANT_COLLECTION_NAME}' con Scalar Quantization (int8)...")
            qdrant_client.recreate_collection(
                collection_name=QDRANT_COLLECTION_NAME,
                vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
                quantization_config=models.ScalarQuantization(
                    scalar=models.ScalarQuantizationConfig(
                        type=models.ScalarType.INT8,
                        quantile=0.99,
                        always_ram=True
                    )
                )
            )

        # Registrar nodos y relaciones en Qdrant
        print("  - Registrando grafo en Qdrant...")
        puntos_a_registrar = []
        for node in grafo_resultante.graph_nodes:
            # Usar un UUID determinista basado en la etiqueta del nodo
            point_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, node.get_label()))
            
            # Crear el payload con los metadatos y relaciones
            payload = node.metadata.copy() # Copiar metadatos existentes como source_id
            payload["node_label"] = node.get_label()
            payload["relationships"] = [
                {"type": edge.relationship_name, "target_id": str(uuid.uuid5(uuid.NAMESPACE_DNS, edge.node_id))}
                for edge in node.relationships
            ]

            puntos_a_registrar.append(
                models.PointStruct(
                    id=point_id,
                    # Asegurarse de que el vector tenga el tamaño correcto (384)
                    vector=node.vector if node.vector and len(node.vector) == 384 else ([0.0] * 384),
                    payload=payload
                )
            )

        if puntos_a_registrar:
            qdrant_client.upsert(
                collection_name=QDRANT_COLLECTION_NAME,
                points=puntos_a_registrar,
                wait=True
            )
            print(f"  - REGISTRO EXITOSO: {len(puntos_a_registrar)} nodos registrados en Qdrant.")
        else:
            print("  - ADVERTENCIA: No hay puntos para registrar en Qdrant.")
        
        return True

    except Exception as e:
        print(f"  - ERROR DE CONEXIÓN/REGISTRO EN QDRANT: {e}")
        print("    Asegúrate de que el contenedor 'pizza_qdrant' esté corriendo.")
        return False

if __name__ == "__main__":
    import asyncio
    # Mock de grafo resultante para la prueba
    class MockNode:
        def __init__(self, node_id, label, metadata=None, relationships=None, vector=None):
            self.node_id = node_id
            self._label = label
            self.metadata = metadata if metadata is not None else {}
            self.relationships = relationships if relationships is not None else []
            self.vector = vector if vector is not None else ([i/384 for i in range(384)]) # Ejemplo de vector

        def get_label(self):
            return self._label

    class MockEdge:
        def __init__(self, relationship_name, node_id):
            self.relationship_name = relationship_name
            self.node_id = node_id

    class MockGraphResult:
        def __init__(self, nodes):
            self.graph_nodes = nodes
    
    mock_nodes = [
        MockNode("node1", "Pizza Margherita", {"source_id": "pb123"}, [MockEdge("CONTAINS", "node2")]),
        MockNode("node2", "Mozzarella Cheese", {"source_id": "pb124"})
    ]
    mock_grafo = MockGraphResult(mock_nodes)

    async def test_run():
        success = await register_graph_in_qdrant(mock_grafo)
        if success:
            print("\nPrueba de registro en Qdrant finalizada con éxito (o con error controlado).")
        else:
            print("\nPrueba de registro en Qdrant fallida.")
    asyncio.run(test_run())
