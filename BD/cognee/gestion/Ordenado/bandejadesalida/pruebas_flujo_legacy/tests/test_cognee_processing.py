import asyncio
import sys
import os

# Añadir el directorio padre al path para poder importar los handlers
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cognee_handler import process_with_cognee

async def main():
    print("INICIANDO PRUEBA DE PROCESAMIENTO CON COGNEE...")
    test_content = "La Pizza Napolitana es un plato tradicional de Italia. Se caracteriza por su masa fina y bordes gruesos."
    
    try:
        grafo_resultante = await process_with_cognee(test_content)
        if grafo_resultante and grafo_resultante.graph_nodes:
            print(f"\nPRUEBA DE COGNEE: ÉXITO. Cognee procesó el texto y generó un grafo con {len(grafo_resultante.graph_nodes)} nodos.")
            return True
        else:
            print("\nPRUEBA DE COGNEE: FALLO. Cognee no generó un grafo a partir del texto.")
            return False
    except Exception as e:
        print(f"\nPRUEBA DE COGNEE: FALLO. Se produjo un error durante el procesamiento: {e}")
        return False

if __name__ == "__main__":
    # IMPORTANTE: Este script debe ser ejecutado con el wrapper 'tron' para manejar el LLM_API_KEY
    # Ejemplo: tron deepseek python gestion-pizza/pruebas_flujo/tests/test_cognee_processing.py
    asyncio.run(main())
