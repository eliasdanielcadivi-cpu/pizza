import os
import yaml
import asyncio
from tqdm import tqdm
import sys

async def main():
    """
    Orquesta la ingesta y cognificación de Cognee, validada contra la documentación.
    """
    print("Cargando configuración desde 'config/config_prueba.yaml'...")
    try:
        with open("config/config_prueba.yaml", "r") as f:
            config = yaml.safe_load(f)
        print("Configuración cargada.")
    except FileNotFoundError:
        print("❌ ERROR: Archivo 'config/config_prueba.yaml' no encontrado.")
        sys.exit(1)
    except yaml.YAMLError as e:
        print(f"❌ ERROR: Error al parsear 'config/config_prueba.yaml': {e}")
        sys.exit(1)

    # --- 1. Configurar Variables de Entorno para Cognee ---
    print("Configurando variables de entorno para Cognee según la documentación...")
    
    # Obtener la ruta absoluta del directorio del proyecto (FINAL)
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
    
    # Construir rutas absolutas para las bases de datos dentro de FINAL
    db_root_abs = os.path.join(project_root, db_cfg['root_path'])
    vector_db_abs = os.path.join(project_root, db_cfg['vector_db_path'])

    os.environ["GRAPH_DATABASE_PROVIDER"] = db_cfg['graph_provider']
    os.environ["VECTOR_DB_PROVIDER"] = db_cfg['vector_provider']
    os.environ["SYSTEM_ROOT_DIRECTORY"] = db_root_abs
    os.environ["VECTOR_DB_URL"] = vector_db_abs


    # Asegurarse de que no haya fallbacks a OpenAI
    os.environ["OPENAI_API_KEY"] = " "
    os.environ["STRUCTURED_OUTPUT_FRAMEWORK"] = "instructor" # Set for LiteLLM + Instructor structured output
    os.environ["LLM_MAX_TOKENS"] = "4096" # Set a reasonable default for max output tokens for LLM, from llm-providers.md
    os.environ["LLM_INSTRUCTOR_MODE"] = "json_mode" # Ensure JSON output for structured tasks

    print("Variables de entorno configuradas.")
    print(f" - Graph Provider: {os.environ['GRAPH_DATABASE_PROVIDER']}")
    print(f" - Vector Provider: {os.environ['VECTOR_DB_PROVIDER']}")
    print(f" - Root Directory for DBs: {os.environ['SYSTEM_ROOT_DIRECTORY']}")
    print(f" - Vector DB Path: {os.environ['VECTOR_DB_URL']}")
    print(f" - Structured Output Framework: {os.environ['STRUCTURED_OUTPUT_FRAMEWORK']}")
    print(f" - LLM Max Tokens: {os.environ['LLM_MAX_TOKENS']}")
    print(f" - LLM Instructor Mode: {os.environ['LLM_INSTRUCTOR_MODE']}")


    # --- 2. Importar y usar Cognee ---
    # La importación se hace aquí para que las variables de entorno se carguen primero
    try:
        import cognee
    except ImportError as e:
        print(f"❌ ERROR: Error al importar 'cognee'. ¿Están instaladas las dependencias? (ejecuta scripts/instalar_dependencias.sh)")
        print(f"Detalle del error: {e}")
        sys.exit(1)

    print("Librería 'cognee' importada correctamente.")
    
    # --- 3. Ejecutar la ingesta ---
    doc_path = config['prueba']['documento_path']
    node_set_name = config['prueba']['node_set']
    
    # Asegurarse de que doc_path sea absoluto y dentro de FINAL/data/
    absolute_doc_path = os.path.abspath(os.path.join(project_root, doc_path))

    print(f"\nIniciando la ingesta del documento: '{absolute_doc_path}'")
    print(f"Se agregará al conjunto de nodos (node_set): '{node_set_name}'")

    try:
        # La poda se realizará manualmente cuando se desee un inicio limpio.
        # Por ahora, se asume que los datos persisten.
        # print("Realizando poda de datos y sistema para un inicio limpio...")
        # await cognee.prune.prune_data()
        # await cognee.prune.prune_system(metadata=True)
        # print("Poda completada.")

        pbar = tqdm(total=1, desc="Añadiendo documento a Cognee")
        await cognee.add(absolute_doc_path, node_set=[node_set_name])
        pbar.update(1)
        pbar.close()
        
        print(f"\nDocumento '{absolute_doc_path}' añadido a '{node_set_name}'.")

        pbar = tqdm(total=1, desc="Cognificando datos")
        await cognee.cognify()
        pbar.update(1)
        pbar.close()

        print(f"\n✅ Ingesta y Cognificación completadas con éxito.")
        print(f"El grafo de conocimiento ha sido construido para el documento '{absolute_doc_path}'.")

    except Exception as e:
        print(f"\n❌ Error durante la ingesta de Cognee: {e}")
        print("Por favor, revisa la configuración, las dependencias y asegúrate de que Ollama esté en ejecución.")
        sys.exit(1)

if __name__ == "__main__":
    # Verificar que el script se ejecuta desde el directorio FINAL
    if os.path.basename(os.getcwd()) != "FINAL":
        print(f"❌ ERROR: Ejecuta este script desde el directorio 'FINAL/'. Actual: {os.getcwd()}")
        sys.exit(1)
        
    asyncio.run(main())
