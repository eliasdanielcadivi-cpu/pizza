#!/usr/bin/env python3
"""
Script de prueba para verificar la inicialización de Cognee
"""
import os
import sys
import asyncio
import yaml

# Configurar rutas
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(script_dir, '..'))

if project_root not in sys.path:
    sys.path.append(project_root)

def setup_env_for_test():
    """Configurar variables de entorno para la prueba"""
    config_path = os.path.join(project_root, "config", "config_lab.yaml")
    
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    
    dc = config['database_config']
    db_root_abs = os.path.join(project_root, dc['root_path'])
    vector_db_abs = os.path.join(project_root, dc['vector_db_path'])

    os.environ["GRAPH_DATABASE_PROVIDER"] = dc['graph_provider']
    os.environ["VECTOR_DB_PROVIDER"] = dc['vector_provider']
    os.environ["SYSTEM_ROOT_DIRECTORY"] = db_root_abs
    os.environ["VECTOR_DB_URL"] = vector_db_abs
    
    # Configurar embedding y LLM
    ec = config['embedding_config']
    os.environ["EMBEDDING_PROVIDER"] = ec['provider']
    os.environ["EMBEDDING_MODEL"] = ec['model']
    os.environ["EMBEDDING_DIMENSIONS"] = str(ec['dimensions'])
    os.environ["HUGGINGFACE_TOKENIZER"] = ec['huggingface_tokenizer']

    lc = config['llm_config']
    os.environ["LLM_PROVIDER"] = lc['provider']
    os.environ["LLM_MODEL"] = lc['model']
    os.environ["LLM_ENDPOINT"] = lc['endpoint']
    os.environ["LLM_API_KEY"] = lc['api_key']  # Asegurarse de incluir la API key

    # Otras configuraciones necesarias
    os.environ["OPENAI_API_KEY"] = " "
    os.environ["STRUCTURED_OUTPUT_FRAMEWORK"] = "instructor"

async def test_cognee_initialization():
    print("🔍 Probando inicialización de Cognee...")
    
    # Configurar entorno
    setup_env_for_test()
    
    try:
        import cognee
        print("✅ Importación de Cognee exitosa")
        
        # Intentar inicializar el sistema
        print("🔧 Inicializando sistema Cognee...")
        await cognee.setup()
        print("✅ Inicialización de Cognee exitosa")
        
        # Probar creación de base de datos
        print("💾 Probando acceso a base de datos...")
        
        # Limpiar cualquier estado previo
        await cognee.prune()
        print("✅ Limpieza de estado anterior completada")
        
        print("🎉 Todas las pruebas pasaron correctamente!")
        
    except Exception as e:
        print(f"❌ Error durante la prueba: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_cognee_initialization())