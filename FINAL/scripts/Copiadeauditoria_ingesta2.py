import os
import yaml
import asyncio
import sys
import logging
import psutil
import time
import shutil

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

# Logging limpio
logging.basicConfig(level=logging.INFO, format='%(message)s')

def cargar_config():
    with open(os.path.join(PROJECT_ROOT, "config/config_optimo.yaml"), "r") as f:
        return yaml.safe_load(f)

async def main():
    print(f"📂 Raíz: {PROJECT_ROOT}")
    config = cargar_config()

    # --- CONFIGURACIÓN DE ENTORNO ---
    # Cognee valida estrictamente que estas variables existan
    
    # 1. Configuración LLM
    os.environ["LLM_PROVIDER"] = "ollama"
    os.environ["LLM_MODEL"] = config['llm_config']['model']
    os.environ["LLM_ENDPOINT"] = config['llm_config']['endpoint'] 
    os.environ["LLM_API_KEY"] = "ollama"
    
    # 2. Configuración Embeddings
    os.environ["EMBEDDING_PROVIDER"] = config['embedding_config']['provider']
    os.environ["EMBEDDING_MODEL"] = config['embedding_config']['model']
    os.environ["EMBEDDING_DIMENSIONS"] = str(config['embedding_config']['dimensions'])
    os.environ["HUGGINGFACE_TOKENIZER"] = config['embedding_config']['huggingface_tokenizer']

    # 3. Configuración de Bases de Datos (CORRECCIÓN CRÍTICA)
    # Sin estas líneas, Cognee usa NetworkX (.pkl) por defecto
    os.environ["GRAPH_DATABASE_PROVIDER"] = config['database_config']['graph_provider'] # "kuzu"
    os.environ["VECTOR_DB_PROVIDER"] = config['database_config']['vector_provider']     # "lancedb"

    # 4. Rutas de Base de Datos
    db_root = os.path.join(PROJECT_ROOT, config['database_config']['root_path'])
    
    # Limpiar entorno anterior para prueba limpia
    if os.path.exists(db_root):
        print(f"🧹 Limpiando base de datos anterior en {db_root}...")
        shutil.rmtree(db_root)
    
    os.environ["SYSTEM_ROOT_DIRECTORY"] = db_root
    os.environ["COGNEE_TELEMETRY_OPT_OUT"] = "true" 
    
    print(f"⚙  Configurado: {os.environ['LLM_MODEL']} en {os.environ['LLM_ENDPOINT']}")
    print(f"🗄  Backend Grafo: {os.environ['GRAPH_DATABASE_PROVIDER']}")
    print(f"🗄  Backend Vector: {os.environ['VECTOR_DB_PROVIDER']}")

    try:
        import cognee
        
        # Ingesta
        doc_path = os.path.join(PROJECT_ROOT, config['general']['documento_path'])
        dataset_name = config['general']['dataset_name']
        
        print(f"\n🚀 Iniciando Ingesta de: {doc_path}")
        start = time.time()
        
        await cognee.prune.prune_data()
        await cognee.prune.prune_system(metadata=True)

        await cognee.add(doc_path, dataset_name=dataset_name)
        print(f"✅ Ingesta OK ({time.time() - start:.2f}s)")

        # Cognificación
        print(f"\n🧠 Iniciando Cognificación (Grafo + Vectores)...")
        start = time.time()

        # Prompt estricto
        instrucciones_estrictas = """
        Analyze the text and extract a knowledge graph with Nodes and Edges.
        CRITICAL RULES:
        1. Every Node MUST have a 'name', 'type', and a 'description'.
        2. The 'description' field is MANDATORY. If unsure, generate a generic description based on the context.
        3. Do not omit the 'description' field under any circumstances.
        """

        await cognee.cognify(
            datasets=[dataset_name],
            custom_prompt=instrucciones_estrictas
        )
        print(f"✅ Cognificación OK ({time.time() - start:.2f}s)")

    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
