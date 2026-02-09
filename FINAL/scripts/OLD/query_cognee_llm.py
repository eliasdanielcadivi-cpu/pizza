import os
import yaml
import asyncio
import argparse
import logging
from typing import List, Optional
import sys

# Configuración básica del logger
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Funciones de Configuración y Entorno ---
def load_config():
    """Carga la configuración desde config/config_prueba.yaml."""
    try:
        with open("config/config_prueba.yaml", "r") as f:
            config = yaml.safe_load(f)
        return config
    except FileNotFoundError:
        logger.error("Error: config/config_prueba.yaml no encontrado. Asegúrate de que existe.")
        sys.exit(1)
    except yaml.YAMLError as e:
        logger.error(f"Error al parsear config/config_prueba.yaml: {e}")
        sys.exit(1)

def setup_cognee_environment(config):
    """Configura las variables de entorno necesarias para Cognee."""
    logger.debug("Configurando variables de entorno para Cognee...")
    
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

    # Configuración de Embeddings
    embedding_cfg = config['embedding_config']
    os.environ["EMBEDDING_PROVIDER"] = embedding_cfg['provider']
    os.environ["EMBEDDING_MODEL"] = embedding_cfg['model']
    os.environ["EMBEDDING_DIMENSIONS"] = str(embedding_cfg['dimensions'])
    os.environ["HUGGINGFACE_TOKENIZER"] = embedding_cfg['huggingface_tokenizer']
    
    # Configuración del LLM (Ollama)
    llm_cfg = config['llm_config']
    os.environ["LLM_PROVIDER"] = llm_cfg['provider']
    os.environ["LLM_MODEL"] = llm_cfg['model']
    os.environ["LLM_ENDPOINT"] = llm_cfg['endpoint']
    os.environ["LLM_API_KEY"] = llm_cfg['api_key']
    
    # Configuración de Bases de Datos Locales (LanceDB y Kuzu)
    db_cfg = config['database_config']
    db_root_abs = os.path.join(project_root, db_cfg['root_path'])
    vector_db_abs = os.path.join(project_root, db_cfg['vector_db_path'])

    os.environ["GRAPH_DATABASE_PROVIDER"] = db_cfg['graph_provider']
    os.environ["VECTOR_DB_PROVIDER"] = db_cfg['vector_provider']
    os.environ["SYSTEM_ROOT_DIRECTORY"] = db_root_abs
    os.environ["VECTOR_DB_URL"] = vector_db_abs

    # Configuración de salida estructurada
    os.environ["STRUCTURED_OUTPUT_FRAMEWORK"] = "instructor"
    os.environ["LLM_MAX_TOKENS"] = "4096"
    os.environ["LLM_INSTRUCTOR_MODE"] = "json_mode"
    
    # Asegurarse de que no haya fallbacks a OpenAI
    os.environ["OPENAI_API_KEY"] = " "

    logger.debug(f" - Graph Provider: {os.environ['GRAPH_DATABASE_PROVIDER']}")
    logger.debug(f" - Vector Provider: {os.environ['VECTOR_DB_PROVIDER']}")
    logger.debug(f" - Root Directory for DBs: {os.environ['SYSTEM_ROOT_DIRECTORY']}")
    logger.debug(f" - Vector DB Path: {os.environ['VECTOR_DB_URL']}")
    logger.debug(f" - Structured Output Framework: {os.environ['STRUCTURED_OUTPUT_FRAMEWORK']}")
    logger.debug(f" - LLM Max Tokens: {os.environ['LLM_MAX_TOKENS']}")
    logger.debug(f" - LLM Instructor Mode: {os.environ['LLM_INSTRUCTOR_MODE']}")
    logger.debug("Variables de entorno configuradas.")

async def main():
    parser = argparse.ArgumentParser(
        description="Cliente CLI para consultar el grafo de conocimiento de Cognee.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "-q", "--query", type=str, required=True,
        help="La pregunta o consulta a realizar al grafo de conocimiento de Cognee."
    )
    parser.add_argument(
        "-m", "--model", type=str,
        help="Modelo LLM de Ollama a usar para la consulta de Cognee (ej. 'gemma3:4b').\n" 
             "Por defecto se usará el modelo configurado en config/config_prueba.yaml."
    )
    parser.add_argument(
        "-st", "--search-type", type=str, default="GRAPH_COMPLETION",
        choices=["GRAPH_COMPLETION", "RAG_COMPLETION", "CHUNKS", "SUMMARIES", 
                 "GRAPH_SUMMARY_COMPLETION", "GRAPH_COMPLETION_COT", 
                 "GRAPH_COMPLETION_CONTEXT_EXTENSION", "NATURAL_LANGUAGE", 
                 "CYPHER", "CODE", "FEELING_LUCKY", "FEEDBACK"],
        help="Tipo de búsqueda a realizar en Cognee.\n"
             "Valores posibles:\n"
             "  GRAPH_COMPLETION (default): QA basado en grafo.\n"
             "  RAG_COMPLETION: RAG sobre chunks de texto.\n"
             "  CHUNKS: Recuperación directa de chunks.\n"
             "  SUMMARIES: Búsqueda sobre resúmenes.\n"
             "  GRAPH_SUMMARY_COMPLETION: QA resumido basado en grafo.\n"
             "  GRAPH_COMPLETION_COT: Cadena de pensamiento sobre el grafo.\n"
             "  GRAPH_COMPLETION_CONTEXT_EXTENSION: Expansión iterativa de contexto.\n"
             "  NATURAL_LANGUAGE: Lenguaje natural a Cypher.\n"
             "  CYPHER: Ejecuta Cypher directamente.\n"
             "  CODE: Recuperación de código.\n"
             "  FEELING_LUCKY: Selección automática de modo.\n"
             "  FEEDBACK: Almacena feedback sobre interacciones recientes."
    )
    parser.add_argument(
        "-k", "--top-k", type=int, default=10,
        help="Número máximo de resultados a devolver (default: 10)."
    )
    parser.add_argument(
        "-s", "--system", type=str,
        help="Prompt del sistema LLM para la consulta de Cognee. Override del prompt interno."
    )
    parser.add_argument(
        "-ns", "--node-set", type=str, action='append',
        help="Nombre(s) del conjunto de nodos (node_set) donde buscar. Puede especificarse múltiples veces.\n" 
             "Ej. '-ns maestro_virgen -ns otro_set'."
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="Habilita la salida detallada de depuración."
    )
    parser.add_argument(
        "-sid", "--session-id", type=str,
        help="ID de sesión para mantener la memoria conversacional."
    )

    args = parser.parse_args()

    if args.verbose:
        logger.setLevel(logging.DEBUG)
        logger.debug("Modo detallado habilitado.")

    # Verificar que el script se ejecuta desde el directorio FINAL
    if os.path.basename(os.getcwd()) != "FINAL":
        logger.error(f"ERROR: Ejecuta este script desde el directorio 'FINAL/'. Actual: {os.getcwd()}")
        sys.exit(1)

    # Cargar y configurar el entorno Cognee
    config = load_config()
    setup_cognee_environment(config)

    # Actualizar el modelo LLM si se especifica via CLI
    if args.model:
        os.environ["LLM_MODEL"] = args.model
        logger.debug(f"Modelo LLM de Cognee sobrescrito a: {args.model}")
    else:
        logger.debug(f"Modelo LLM de Cognee por defecto: {os.environ['LLM_MODEL']}")


    # Importar Cognee después de configurar las variables de entorno
    try:
        import cognee
        from cognee import SearchType
    except ImportError as e:
        logger.error(f"Error al importar 'cognee'. ¿Están instaladas las dependencias? (ejecuta scripts/instalar_dependencias.sh)")
        logger.error(f"Detalle del error: {e}")
        sys.exit(1)

    logger.info(f"Realizando consulta a Cognee con '{args.search_type}' search type...")

    try:
        search_type_enum = getattr(SearchType, args.search_type)
        
        # Opciones para cognee.search()
        search_options = {
            "query_text": args.query,
            "query_type": search_type_enum,
            "top_k": args.top_k,
        }
        if args.system:
            search_options["system_prompt"] = args.system
        if args.node_set:
            search_options["node_name"] = args.node_set
        if args.session_id:
            search_options["session_id"] = args.session_id

        # Para pasar opciones adicionales del LLM (temperature, num_predict, num_ctx, etc.)
        # Cognee las espera como env vars o a través de su propia configuración.
        # Aquí, estamos usando las env vars ya configuradas por setup_cognee_environment.
        
        results = await cognee.search(**search_options)
        
        print("\n" + "="*70)
        print(f"CONSULTA: {args.query}")
        print(f"TIPO DE BÚSQUEDA: {args.search_type}")
        print(f"MODELO LLM UTILIZADO (Cognee): {os.environ['LLM_MODEL']}")
        if args.node_set:
            print(f"NODE_SETS: {', '.join(args.node_set)}")
        print("\nRESULTADOS DEVUELTOS POR COGNEE:")
        
        # Imprimir resultados de forma más legible si son una lista de objetos
        if isinstance(results, list):
            for i, item in enumerate(results):
                print(f"--- Resultado {i+1} ---")
                if isinstance(item, dict):
                    print(json.dumps(item, indent=2, ensure_ascii=False))
                else:
                    print(item)
        else:
            print(results) # Para resultados que no son lista (ej. una string directamente) 
        
        print("="*70 + "\n")

    except Exception as e:
        logger.error(f"Error durante la consulta a Cognee: {e}")
        logger.error("Asegúrate de que el servidor de Ollama esté ejecutándose, los modelos estén descargados y Cognee haya sido ingerido.")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())