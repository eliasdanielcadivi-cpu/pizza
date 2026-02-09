#!/usr/bin/env python3
"""
Script para inicializar Cognee con los datos necesarios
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

async def initialize_cognee():
    """Inicializar Cognee con los datos necesarios"""
    print("🔧 Inicializando Cognee con datos...")
    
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
        
        # Verificar archivo de datos
        data_file_path = os.path.join(project_root, config['ingesta']['documento_path'])
        print(f"📁 Archivo de datos: {data_file_path}")
        print(f"   Existe: {os.path.exists(data_file_path)}")
        
        if not os.path.exists(data_file_path):
            print("❌ El archivo de datos no existe, deteniendo inicialización.")
            return False
        
        # Limpiar sistema (opcional, solo si queremos empezar desde cero)
        print("🧹 Limpiando sistema...")
        try:
            await cognee.prune.prune_system(metadata=True)
            print("✅ Limpieza completada")
        except Exception as e:
            print(f"⚠️ Error durante la limpieza (posiblemente normal): {str(e)}")
        
        # Inicializar sistema
        print("⚙️ Inicializando sistema...")
        await cognee.init()
        print("✅ Inicialización del sistema completada")
        
        # Realizar la ingesta de datos
        print("📥 Realizando ingesta de datos...")
        await cognee.ingest([data_file_path], config['ingesta']['node_set'])
        print("✅ Ingesta de datos completada")
        
        # Verificar que los datos se hayan indexado correctamente
        print("🔍 Verificando datos indexados...")
        try:
            result = await cognee.search(
                query_text="¿Qué tipo de documento es este?",
                query_type=SearchType.CHUNKS,
                top_k=1,
                only_context=True
            )
            print(f"✅ Búsqueda de verificación completada. Resultado: {len(result) if isinstance(result, list) else 'single result'}")
        except Exception as e:
            print(f"⚠️ Error en la verificación: {str(e)}")
        
        print("\n🎉 Inicialización completada exitosamente!")
        print("Ya puedes usar el script lab_vivo.py para hacer preguntas.")
        
        return True
        
    except Exception as e:
        print(f"❌ Error durante la inicialización: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = asyncio.run(initialize_cognee())
    if success:
        print("\n✅ El sistema está listo para usar con lab_vivo.py")
    else:
        print("\n❌ Ocurrió un error durante la inicialización")