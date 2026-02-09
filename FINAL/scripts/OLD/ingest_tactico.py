import os
import yaml
import asyncio
import sys
from tqdm import tqdm

# Asegurar que estamos en el path correcto
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def cargar_config():
    try:
        with open("config/config_optimo.yaml", "r") as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"❌ Error cargando config: {e}")
        sys.exit(1)

async def main():
    config = cargar_config()
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

    # 1. Configuración de Entorno (Setup Configuration - Línea 1920)
    print("⚙️  Aplicando configuración táctica de bajo consumo...")
    
    os.environ["EMBEDDING_PROVIDER"] = config['embedding_config']['provider']
    os.environ["EMBEDDING_MODEL"] = config['embedding_config']['model']
    os.environ["EMBEDDING_DIMENSIONS"] = str(config['embedding_config']['dimensions'])
    os.environ["HUGGINGFACE_TOKENIZER"] = config['embedding_config']['huggingface_tokenizer']
    
    os.environ["LLM_PROVIDER"] = config['llm_config']['provider']
    os.environ["LLM_MODEL"] = config['llm_config']['model']
    os.environ["LLM_ENDPOINT"] = config['llm_config']['endpoint']
    os.environ["LLM_API_KEY"] = config['llm_config']['api_key']
    os.environ["LLM_INSTRUCTOR_MODE"] = config['llm_config']['instructor_mode']

    # Rutas de Base de Datos
    os.environ["GRAPH_DATABASE_PROVIDER"] = config['database_config']['graph_provider']
    os.environ["VECTOR_DB_PROVIDER"] = config['database_config']['vector_provider']
    os.environ["SYSTEM_ROOT_DIRECTORY"] = os.path.join(project_root, config['database_config']['root_path'])
    os.environ["VECTOR_DB_URL"] = os.path.join(project_root, config['database_config']['vector_db_path'])

    # Variables críticas para estabilidad
    os.environ["OPENAI_API_KEY"] = "sk-dummy" # Evita fallos si busca la key por defecto
    os.environ["STRUCTURED_OUTPUT_FRAMEWORK"] = "instructor"

    # 2. Importación Diferida (Crucial para que tome las ENV vars)
    try:
        import cognee
        from cognee.modules.engine.models.node_set import NodeSet
    except ImportError:
        print("❌ Error: Instala cognee primero.")
        sys.exit(1)

    # 3. Limpieza y Preparación (Quickstart - Línea 103)
    print("🧹 Ejecutando Poda (Pruning) para inicio limpio...")
    await cognee.prune.prune_data()
    await cognee.prune.prune_system(metadata=True)
    
    # 4. Ingesta (Add - Línea 832)
    doc_path = os.path.join(project_root, config['general']['documento_path'])
    dataset_name = config['general']['dataset_name']
    
    if not os.path.exists(doc_path):
        print(f"❌ El documento no existe: {doc_path}")
        sys.exit(1)

    print(f"📥 Ingestando: {doc_path} en dataset: {dataset_name}")
    # Nota: Usamos dataset_name para agrupar, node_set es para etiquetado semántico (Línea 1540)
    await cognee.add(doc_path, dataset_name=dataset_name)

    # 5. Cognificación (Cognify - Línea 986)
    print("🧠 Iniciando Cognificación (Generación de Grafo y Vectores)...")
    # Esto usará el LLM ligero (llama3.2:3b) configurado
    await cognee.cognify(datasets=[dataset_name])

    print("\n✅ Proceso Táctico Completado.")
    print(f"   Modelo LLM usado: {config['llm_config']['model']}")
    print(f"   Modelo Embed usado: {config['embedding_config']['model']}")

if __name__ == "__main__":
    asyncio.run(main())
