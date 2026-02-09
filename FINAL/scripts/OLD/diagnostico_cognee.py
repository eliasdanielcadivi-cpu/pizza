#!/usr/bin/env python3
"""
Script de diagnóstico para verificar el problema con la base de datos de Cognee
"""
import os
import sys
import yaml
import asyncio

# Configurar rutas
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(script_dir, '..'))

if project_root not in sys.path:
    sys.path.append(project_root)

def setup_env():
    """Configurar variables de entorno como en lab_vivo.py"""
    config_path = os.path.join(project_root, "config", "config_lab.yaml")
    
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    
    ec = config['embedding_config']
    os.environ["EMBEDDING_PROVIDER"] = ec['provider']
    os.environ["EMBEDDING_MODEL"] = ec['model']
    os.environ["EMBEDDING_DIMENSIONS"] = str(ec['dimensions'])
    os.environ["HUGGINGFACE_TOKENIZER"] = ec['huggingface_tokenizer']

    lc = config['llm_config']
    os.environ["LLM_PROVIDER"] = lc['provider']
    os.environ["LLM_MODEL"] = lc['model']
    os.environ["LLM_ENDPOINT"] = lc['endpoint']
    os.environ["LLM_API_KEY"] = lc['api_key']

    dc = config['database_config']
    db_root_abs = os.path.join(project_root, dc['root_path'])
    vector_db_abs = os.path.join(project_root, dc['vector_db_path'])

    os.environ["GRAPH_DATABASE_PROVIDER"] = dc['graph_provider']
    os.environ["VECTOR_DB_PROVIDER"] = dc['vector_provider']
    os.environ["SYSTEM_ROOT_DIRECTORY"] = db_root_abs
    os.environ["VECTOR_DB_URL"] = vector_db_abs

    os.environ["OPENAI_API_KEY"] = " "
    os.environ["STRUCTURED_OUTPUT_FRAMEWORK"] = "instructor"
    os.environ["LLM_MAX_TOKENS"] = "4096"
    os.environ["LLM_INSTRUCTOR_MODE"] = "json_mode"
    
    print(f"Variables de entorno configuradas:")
    print(f"  SYSTEM_ROOT_DIRECTORY: {os.environ.get('SYSTEM_ROOT_DIRECTORY')}")
    print(f"  VECTOR_DB_URL: {os.environ.get('VECTOR_DB_URL')}")
    
    # Verificar existencia de directorios
    print(f"\nVerificación de directorios:")
    print(f"  SYSTEM_ROOT_DIRECTORY existe: {os.path.exists(os.environ.get('SYSTEM_ROOT_DIRECTORY'))}")
    print(f"  VECTOR_DB_URL existe: {os.path.exists(os.environ.get('VECTOR_DB_URL'))}")
    
    if os.path.exists(os.environ.get('SYSTEM_ROOT_DIRECTORY')):
        print(f"  Contenido de SYSTEM_ROOT_DIRECTORY:")
        for item in os.listdir(os.environ.get('SYSTEM_ROOT_DIRECTORY')):
            print(f"    - {item}")

async def test_cognee_with_data_ingestion():
    """Probar Cognee con ingesta de datos como en el archivo original"""
    print("\n🔍 Probando Cognee con ingesta de datos...")
    
    # Configurar entorno
    setup_env()
    
    try:
        import cognee
        from cognee import SearchType
        
        print("✅ Importación de Cognee exitosa")
        
        # Obtener configuración
        config_path = os.path.join(project_root, "config", "config_lab.yaml")
        with open(config_path, "r") as f:
            config = yaml.safe_load(f)
        
        # Preparar archivo de datos
        data_file_path = os.path.join(project_root, config['ingesta']['documento_path'])
        print(f"📁 Archivo de datos: {data_file_path}")
        print(f"   Existe: {os.path.exists(data_file_path)}")
        
        if not os.path.exists(data_file_path):
            print("❌ El archivo de datos no existe, creando uno de prueba...")
            os.makedirs(os.path.dirname(data_file_path), exist_ok=True)
            with open(data_file_path, 'w') as f:
                f.write("# Documento de prueba\n\nEste es un documento de prueba para Cognee.\n\n## Sección 1\nContenido de prueba.")
        
        # Intentar hacer una búsqueda simple
        print("\n🔍 Intentando hacer una búsqueda...")
        
        # Antes de buscar, asegurémonos de que hay datos indexados
        # Intentaremos hacer una ingesta simple primero
        print("📝 Intentando ingesta de datos...")
        try:
            # Agregar datos al sistema
            await cognee.add([data_file_path])
            
            # Realizar la ingesta
            await cognee.prune.prune_system(metadata=True)
            await cognee.init()
            await cognee.ingest([data_file_path], config['ingesta']['node_set'])
            
            print("✅ Ingesta de datos completada")
        except Exception as e:
            print(f"⚠️ Error durante la ingesta (posiblemente normal si ya hay datos): {str(e)}")
        
        # Ahora intentar la búsqueda
        result = await cognee.search(
            query_text="¿Qué contiene este documento?",
            query_type=SearchType.CHUNKS,
            top_k=2,
            only_context=True
        )
        
        print("✅ Búsqueda completada exitosamente")
        print(f"   Resultado: {str(result)[:200]}...")
        
    except Exception as e:
        print(f"❌ Error durante la prueba: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_cognee_with_data_ingestion())