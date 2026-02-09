import asyncio
import sys
import os

# Añadir el directorio padre al path para poder importar los handlers
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from qdrant_handler import register_graph_in_qdrant
from qdrant_client import models
import uuid

# Mock de grafo resultante para la prueba
class MockNode:
    def __init__(self, node_id, label, metadata=None, relationships=None, vector=None):
        self.node_id = node_id
        self._label = label
        self.metadata = metadata if metadata is not None else {}
        self.relationships = relationships if relationships is not None else []
        # Generar un vector aleatorio si no se proporciona uno
        self.vector = vector if vector is not None else ([float(i)/384 for i in range(384)])

    def get_label(self):
        return self._label

class MockEdge:
    def __init__(self, relationship_name, node_id):
        self.relationship_name = relationship_name
        self.node_id = node_id

class MockGraphResult:
    def __init__(self, nodes):
        self.graph_nodes = nodes

async def main():
    print("INICIANDO PRUEBA DE CONEXIÓN A QDRANT...")
    
    # Crear un grafo de prueba con UUIDs únicos para los nodos
    node1_id = str(uuid.uuid4())
    node2_id = str(uuid.uuid4())
    node3_id = str(uuid.uuid4())

    mock_nodes = [
        MockNode(node1_id, "Producto X", {"source_id": "mock_pb_001"}, [MockEdge("TIENE_COMPONENTE", node2_id)]),
        MockNode(node2_id, "Componente Y", {"source_id": "mock_pb_002"}, [MockEdge("ES_PARTE_DE", node1_id)]),
        MockNode(node3_id, "Caracteristica Z", {"source_id": "mock_pb_003"}, [MockEdge("AFECTA_A", node1_id), MockEdge("AFECTA_A", node2_id)])
    ]
    mock_grafo = MockGraphResult(mock_nodes)

    success = await register_graph_in_qdrant(mock_grafo)
    
    if success:
        print("\nPRUEBA DE QDRANT: ÉXITO. Se pudo registrar el grafo de prueba.")
        return True
    else:
        print("\nPRUEBA DE QDRANT: FALLO. No se pudo registrar el grafo de prueba.")
        return False

if __name__ == "__main__":
    asyncio.run(main())
