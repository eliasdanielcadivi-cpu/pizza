import os
import yaml
import asyncio
import sys
import logging
import time
import shutil
import argparse

# --- BUSCADOR DE RAÍZ ---
def encontrar_raiz():
    ruta_actual = os.path.abspath(os.path.dirname(__file__))
    while True:
        if os.path.exists(os.path.join(ruta_actual, "config")):
            return ruta_actual
        parent = os.path.dirname(ruta_actual)
        if parent == ruta_actual:
            raise Exception("❌ No se pudo encontrar la raíz del proyecto")
        ruta_actual = parent

PROJECT_ROOT = encontrar_raiz()
sys.path.append(PROJECT_ROOT)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def cargar_config():
    with open(os.path.join(PROJECT_ROOT, "config/config_optimo.yaml"), "r") as f:
        return yaml.safe_load(f)

async def main():
    parser = argparse.ArgumentParser(description='Ingesta Táctica de Cognee')
    parser.add_argument('chunk_size', type=int, nargs='?', default=1024, help='Tamaño del chunk')
    args = parser.parse_args()
    CHUNK_SIZE = args.chunk_size

    # 1. CARGAR CONFIGURACIÓN
    config_yaml = cargar_config()
    perfil_nombre = config_yaml['llm_config']['active_profile']
    perfil_datos = config_yaml['llm_config']['profiles'][perfil_nombre]

    print(f"📂 Raíz: {PROJECT_ROOT}")
    print(f"🧠 Perfil LLM: {perfil_nombre.upper()} | Modelo: {perfil_datos['model']}")

    # 2. INYECCIÓN DE VARIABLES DE ENTORNO
    # Cognee genérico
    os.environ["LLM_PROVIDER"] = perfil_datos['provider']
    os.environ["LLM_MODEL"] = perfil_datos['model']
    os.environ["LLM_ENDPOINT"] = perfil_datos['endpoint']
    os.environ["LLM_API_KEY"] = perfil_datos['api_key']

    # --- CORRECCIÓN BASADA EN DOCS LITELLM ---
    # Si el modelo tiene el prefijo 'deepseek/', LiteLLM busca DEEPSEEK_API_KEY
    if "deepseek/" in perfil_datos['model']:
        os.environ["DEEPSEEK_API_KEY"] = perfil_datos['api_key']
        print("✅ Variable DEEPSEEK_API_KEY configurada para LiteLLM")

    # Embeddings
    os.environ["EMBEDDING_PROVIDER"] = config_yaml['embedding_config']['provider']
    os.environ["EMBEDDING_MODEL"] = config_yaml['embedding_config']['model']
    os.environ["EMBEDDING_DIMENSIONS"] = str(config_yaml['embedding_config']['dimensions'])
    os.environ["HUGGINGFACE_TOKENIZER"] = config_yaml['embedding_config']['huggingface_tokenizer']

    # Bases de datos
    os.environ["GRAPH_DATABASE_PROVIDER"] = "kuzu"
    os.environ["VECTOR_DB_PROVIDER"] = "lancedb"

    db_root = os.path.join(PROJECT_ROOT, config_yaml['database_config']['root_path'])
    os.environ["SYSTEM_ROOT_DIRECTORY"] = db_root
    os.environ["COGNEE_TELEMETRY_OPT_OUT"] = "true"

    # 3. IMPORTAR COGNEE
    import cognee
    from cognee import config as cognee_config

    # Limpieza
    if os.path.exists(db_root):
        print(f"🧹 Limpiando base de datos en {db_root}...")
        shutil.rmtree(db_root)

    try:
        # Configuración interna explícita
        cognee_config.llm_provider = perfil_datos['provider']
        cognee_config.llm_model = perfil_datos['model']
        cognee_config.llm_endpoint = perfil_datos['endpoint']
        cognee_config.llm_api_key = perfil_datos['api_key']
        cognee_config.chunk_size = CHUNK_SIZE
        
        doc_path = os.path.join(PROJECT_ROOT, config_yaml['general']['documento_path'])
        dataset_name = config_yaml['general']['dataset_name']
        
        print(f"\n🚀 Iniciando Ingesta...")
        start_time = time.time()
        
        await cognee.prune.prune_data()
        await cognee.prune.prune_system(metadata=True)
        await cognee.add(doc_path, dataset_name=dataset_name)
        
        print(f"✅ Ingesta completada ({time.time() - start_time:.2f}s)")

        print(f"\n🧠 Iniciando Cognificación con {perfil_datos['model']}...")
        start_time = time.time()

        # Prompt estricto
        instrucciones = """
        Analyze the text and extract a knowledge graph.
        Nodes must have 'name', 'type', and 'description'.
        """

        await cognee.cognify(
            datasets=[dataset_name],
            custom_prompt=instrucciones
        )
        print(f"✅ Cognificación completada ({time.time() - start_time:.2f}s)")

    except Exception as e:
        print(f"\n❌ ERROR CRÍTICO: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
