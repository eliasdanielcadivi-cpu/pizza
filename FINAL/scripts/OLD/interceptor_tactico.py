import os
import yaml
import asyncio
import sys
import json
from uuid import UUID

# Asegurar path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

class UUIDEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, UUID): return str(obj)
        return super().default(obj)

async def main():
    # Cargar misma config optimizada
    with open("config/config_optimo.yaml", "r") as f:
        config = yaml.safe_load(f)
    
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    
    # Configurar ENV (Idéntico a ingesta)
    os.environ["EMBEDDING_PROVIDER"] = config['embedding_config']['provider']
    os.environ["EMBEDDING_MODEL"] = config['embedding_config']['model']
    os.environ["EMBEDDING_DIMENSIONS"] = str(config['embedding_config']['dimensions'])
    os.environ["HUGGINGFACE_TOKENIZER"] = config['embedding_config']['huggingface_tokenizer']
    os.environ["LLM_PROVIDER"] = config['llm_config']['provider']
    os.environ["LLM_MODEL"] = config['llm_config']['model']
    os.environ["LLM_ENDPOINT"] = config['llm_config']['endpoint']
    os.environ["LLM_API_KEY"] = config['llm_config']['api_key']
    os.environ["GRAPH_DATABASE_PROVIDER"] = config['database_config']['graph_provider']
    os.environ["VECTOR_DB_PROVIDER"] = config['database_config']['vector_provider']
    os.environ["SYSTEM_ROOT_DIRECTORY"] = os.path.join(project_root, config['database_config']['root_path'])
    os.environ["VECTOR_DB_URL"] = os.path.join(project_root, config['database_config']['vector_db_path'])
    os.environ["OPENAI_API_KEY"] = "sk-dummy"
    os.environ["STRUCTURED_OUTPUT_FRAMEWORK"] = "instructor"

    import cognee
    from cognee import SearchType

    # Interfaz simple
    query = input("\n🔍 Introduce tu consulta táctica: ")
    
    print(f"\n📡 Buscando contexto para: '{query}'...")
    print("   (Modo: only_context=True - Sin generación LLM)")

    # Búsqueda Táctica (Search Basics - Línea 3406)
    # Usamos GRAPH_COMPLETION para ver nodos y vectores
    results = await cognee.search(
        query_text=query,
        query_type=SearchType.GRAPH_COMPLETION,
        top_k=5,
        datasets=[config['general']['dataset_name']], # Acotar búsqueda
        only_context=True 
    )

    print("\n" + "="*60)
    print("🧩 CONTEXTO RECUPERADO (Raw Data)")
    print("="*60)
    
    try:
        print(json.dumps(results, indent=2, cls=UUIDEncoder, ensure_ascii=False))
    except Exception as e:
        print(results)
    
    print("="*60 + "\n")

if __name__ == "__main__":
    asyncio.run(main())
