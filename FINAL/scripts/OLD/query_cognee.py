import yaml
import os
import sys
import time
import argparse
from datetime import datetime

# --- Funciones de Configuración (Ejecutadas ANTES de importar Cognee) ---

def cargar_configuracion():
    """Carga las configuraciones globales y de la prueba actual."""
    try:
        with open('config/config_global.yaml', 'r') as f:
            config_global = yaml.safe_load(f)
        with open('config/config_prueba_actual.yaml', 'r') as f:
            config_prueba = yaml.safe_load(f)
        with open('config/models_config.yaml', 'r') as f:
            models_config = yaml.safe_load(f)
        
        modelo_seleccionado_label = config_prueba['prueba_activa']['embedding_config']['modelo_label']
        config_modelo_actual = next((item for item in models_config['models'] if item["label"] == modelo_seleccionado_label), None)

        if not config_modelo_actual:
            raise ValueError(f"No se encontró el modelo con la etiqueta '{modelo_seleccionado_label}' en models_config.yaml")

        config_prueba['prueba_activa']['embedding_config']['details'] = config_modelo_actual
        
        return config_global, config_prueba
    except Exception as e:
        print(f"Error fatal al cargar configuración: {e}")
        sys.exit(1)

def configurar_entorno_pre_import(config_global, config_prueba):
    """Configura las variables de entorno de Cognee ANTES de que el módulo sea importado."""
    print("Configurando variables de ambiente para Cognee (pre-import)...")
    
    proyecto_root = os.getcwd()
    modelos_path = os.path.abspath(os.path.join(proyecto_root, config_global['rutas']['modelos']))
    db_path = os.path.abspath(os.path.join(proyecto_root, config_global['rutas']['db']))
    qdrant_db_path = os.path.abspath(os.path.join(proyecto_root, config_global['bases_de_datos']['qdrant_path']))
    kuzu_db_path = os.path.abspath(os.path.join(proyecto_root, config_global['bases_de_datos']['kuzu_path']))

    os.makedirs(modelos_path, exist_ok=True)
    os.makedirs(qdrant_db_path, exist_ok=True)
    os.makedirs(kuzu_db_path, exist_ok=True)

    os.environ['OLLAMA_MODELS'] = modelos_path
    os.environ['HF_HOME'] = modelos_path
    os.environ['HUGGINGFACE_HUB_CACHE'] = modelos_path
    
    os.environ["ENABLE_BACKEND_ACCESS_CONTROL"] = "false"
    os.environ["COGNEE_DATABASE_PATH"] = db_path
    
    os.environ["GRAPH_DATABASE_PROVIDER"] = "kuzu"
    os.environ["KUZU_DATABASE_PATH"] = kuzu_db_path

    os.environ["VECTOR_DATABASE_PROVIDER"] = "qdrant"
    os.environ["QDRANT_PATH"] = qdrant_db_path

    os.environ["EMBEDDING_PROVIDER"] = config_prueba['prueba_activa']['embedding_config']['details']['provider']
    os.environ["EMBEDDING_MODEL"] = config_prueba['prueba_activa']['embedding_config']['details']['name']
    os.environ["EMBEDDING_DIMENSIONS"] = str(config_prueba['prueba_activa']['embedding_config']['details']['dimensions'])
    
    os.environ["LLM_PROVIDER"] = "ollama"
    os.environ["LLM_MODEL"] = config_global['modelos_extraccion_llm']['modelo_llm'] # Asegurarse de que LLM_MODEL también esté establecido
    os.environ["LLM_API_KEY"] = "ollama" # Según la documentación de Ollama
    os.environ["LLM_ENDPOINT"] = "http://localhost:11434/v1" # Según la documentación de Ollama
    
    # Asegurarse de que OPENAI_API_KEY, si existe, esté vacío o no set para evitar conflictos
    os.environ["OPENAI_API_KEY"] = ""

    # Esta variable es crucial para que fastembed use el tokenizador correcto
    if config_prueba['prueba_activa']['embedding_config']['details']['provider'] == 'fastembed':
        os.environ["HUGGINGFACE_TOKENIZER"] = config_prueba['prueba_activa']['embedding_config']['details']['name']

    print("Variables de Entorno de Cognee configuradas.")


# --- Carga y Configuración INICIAL ---
# Esto se ejecuta una sola vez al iniciar el script.
if __name__ == '__main__':
    # Cargar configuraciones de los YAMLs
    config_global, config_prueba = cargar_configuracion()
    # Configurar el entorno ANTES de importar cognee
    configurar_entorno_pre_import(config_global, config_prueba)


# --- AHORA se puede importar Cognee y otras librerías ---
import cognee
from qdrant_client import QdrantClient
import asyncio

# --- Funciones Reutilizables (las que no dependen de la config inicial) ---

def get_nested_value(data, keys):
    """Accede a un valor anidado en un diccionario usando una lista de claves."""
    for key in keys:
        if isinstance(data, dict) and key in data:
            data = data[key]
        else:
            return None
    return data

def set_nested_value(data, keys, value):
    """Establece un valor anidado en un diccionario usando una lista de claves."""
    current = data
    for i, key in enumerate(keys):
        if i == len(keys) - 1:
            current[key] = value
        else:
            if key not in current or not isinstance(current[key], dict):
                current[key] = {}
            current = current[key]
    return data

def update_yaml_config(file_path, key_value_pairs):
    """Actualiza un archivo YAML con los pares clave-valor proporcionados."""
    try:
        with open(file_path, 'r') as f:
            config = yaml.safe_load(f) or {}

        for key_path, value_str in key_value_pairs.items():
            keys = key_path.split('.')
            try:
                if value_str.lower() == 'true': value = True
                elif value_str.lower() == 'false': value = False
                elif '.' in value_str and value_str.replace('.', '', 1).isdigit(): value = float(value_str)
                elif value_str.isdigit(): value = int(value_str)
                else: value = value_str
            except ValueError:
                value = value_str
            
            config = set_nested_value(config, keys, value)
            print(f"Parámetro '{key_path}' actualizado a '{value}'.")

        with open(file_path, 'w') as f:
            yaml.safe_dump(config, f, indent=2, sort_keys=False)
        return True
    except Exception as e:
        print(f"Error al actualizar el archivo YAML '{file_path}': {e}")
        return False

# --- Lógica de la Aplicación ---

def preparar_qdrant_collection(config_global, config_prueba):
    """Asegura que la colección de Qdrant exista."""
    qdrant_db_path = os.path.abspath(os.path.join(os.getcwd(), config_global['bases_de_datos']['qdrant_path']))
    qdrant_client = QdrantClient(path=qdrant_db_path)
    collection_name = "cognee_test_collection"

    if not qdrant_client.collection_exists(collection_name=collection_name):
        print(f"Creando colección Qdrant '{collection_name}'...")
        qdrant_client.create_collection(
            collection_name=collection_name,
            vectors_config={
                "size": config_prueba['prueba_activa']['embedding_config']['details']['dimensions'],
                "distance": "Cosine", "on_disk": True
            },
            quantization_config={"scalar": {"type": "int8", "quantile": 0.99, "always_ram": False}},
            on_disk_payload=True
        )
    else:
        print(f"Colección Qdrant '{collection_name}' ya existe.")
    return qdrant_client

async def process_document_with_cognee(file_path):
    """Procesa un documento (ingesta y cognificación) usando las funciones reales de Cognee."""
    print(f"\n--- Iniciando ingesta de '{file_path}' con Cognee real ---")
    try:
        # Usar 'node_set' como se indica en los ejemplos de la documentación
        await cognee.add(file_path, node_set=["cognee_test_collection"])
        print(f"Datos de '{file_path}' añadidos al node_set 'cognee_test_collection'.")
        
        # Cognify se llama sin parámetros según los ejemplos
        await cognee.cognify()
        print("Datos cognificados y grafo construido.")
        return True
    except Exception as e:
        print(f"Error durante el procesamiento del documento con Cognee real: {e}")
        return False

async def ejecutar_consulta_cognee(query, config_global, config_prueba):
    """Ejecuta una consulta real a Cognee y devuelve un resultado formateado."""
    print(f"\nEjecutando consulta real a Cognee: '{query}'...")
    
    prueba_config = config_prueba['prueba_activa']
    modelo_utilizado = prueba_config['embedding_config']['details']['label']
    
    try:
        # Usar 'query_text' y 'query_type' según los ejemplos
        search_results = await cognee.search(
            query_text = query,
            query_type = cognee.SearchType.GRAPH_COMPLETION,
        )
        
        return {
            "pregunta_usuario": query,
            "modelo_utilizado": modelo_utilizado,
            "resultados": search_results,
        }
    except Exception as e:
        print(f"Error durante la búsqueda real con Cognee: {e}")
        return {"pregunta_usuario": query, "error": str(e)}

def imprimir_resultado(resultado):
    """Imprime el resultado de la consulta de forma legible."""
    print("\n" + "="*70)
    print(f"CONSULTA: {resultado['pregunta_usuario']}")
    if "error" in resultado:
        print(f"ERROR: {resultado['error']}")
    else:
        print(f"MODELO UTILIZADO: {resultado['modelo_utilizado']}")
        print("\nRESULTADOS DEVUELTOS POR COGNEE:")
        # Imprimir el objeto de resultados directamente para inspección
        print(resultado['resultados'])
    print("="*70 + "\n")

async def main():
    parser = argparse.ArgumentParser(description="Laboratorio Cognitivo FINAL (Modo Consulta CLI)")
    parser.add_argument("-q", "--query", type=str, help="Realiza una consulta no interactiva a Cognee.")
    parser.add_argument("--ingest", type=str, help="Ruta al documento a ingerir.")
    parser.add_argument("--set", nargs='*', help="Modifica parámetros en config/config_prueba_actual.yaml.")
    parser.add_argument("--show-config", action="store_true", help="Muestra la configuración actual.")
    
    args = parser.parse_args()

    if os.path.basename(os.getcwd()) != "FINAL":
        print(f"ERROR: Ejecuta este script desde el directorio 'FINAL/'. Actual: {os.getcwd()}")
        sys.exit(1)

    if args.set:
        print("Aplicando cambios de perilleo a config/config_prueba_actual.yaml...")
        key_value_pairs = {item.split('=', 1)[0]: item.split('=', 1)[1] for item in args.set if '=' in item}
        if not update_yaml_config('config/config_prueba_actual.yaml', key_value_pairs):
            sys.exit(1)
        print("Cambios aplicados. Por favor, reinicia el script para que los cambios en el entorno tengan efecto.")
        sys.exit(0)

    # La configuración global y de prueba ya se cargó al inicio del script.
    # Ahora solo preparamos Qdrant
    qdrant_client = preparar_qdrant_collection(config_global, config_prueba)
    
    if args.show_config:
        print("\n--- Configuración Actual de config_prueba_actual.yaml ---")
        with open('config/config_prueba_actual.yaml', 'r') as f:
            print(f.read())
        print("----------------------------------------------------\n")

    if args.ingest:
        if not os.path.exists(args.ingest):
            print(f"Error: El archivo '{args.ingest}' no se encontró.")
            sys.exit(1)
        
        await process_document_with_cognee(args.ingest)
        qdrant_client.close()
        sys.exit(0)

    if args.query:
        resultado = await ejecutar_consulta_cognee(args.query, config_global, config_prueba)
        imprimir_resultado(resultado)
    else:
        # Modo interactivo
        print("\n" + "#"*70)
        print("  Bienvenido al Laboratorio Cognitivo FINAL (Modo Consulta CLI Interactivo)")
        print("  Escribe tu pregunta a Cognee. Escribe 'salir' para terminar.")
        print("#"*70 + "\n")
        while True:
            try:
                query = input("Tu pregunta a Cognee > ").strip()
                if query.lower() == 'salir': break
                if not query: continue
                resultado = await ejecutar_consulta_cognee(query, config_global, config_prueba)
                imprimir_resultado(resultado)
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Ocurrió un error: {e}")
        print("\nSaliendo del Laboratorio Cognitivo.")

    qdrant_client.close()

if __name__ == "__main__":
    asyncio.run(main())