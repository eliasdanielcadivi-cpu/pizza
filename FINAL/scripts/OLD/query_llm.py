import argparse
import asyncio
import os
import sys
import logging
import yaml
import json

# Configuración básica del logger
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Funciones de Configuración y Entorno ---
def load_ollama_config_from_yaml(config_file='config/config_prueba.yaml'):
    """Carga la configuración de Ollama desde un archivo YAML."""
    try:
        with open(config_file, 'r') as f:
            config = yaml.safe_load(f)
        return config.get('llm_config', {})
    except FileNotFoundError:
        logger.warning(f"Archivo de configuración '{config_file}' no encontrado. Usando configuración por defecto.")
        return {}
    except yaml.YAMLError as e:
        logger.error(f"Error al parsear el archivo YAML '{config_file}': {e}")
        sys.exit(1)

def get_ollama_client_async():
    """
    Importa y devuelve el cliente de Ollama asíncrono.
    Realiza la importación aquí para permitir la configuración previa de variables de entorno.
    """
    try:
        import ollama
        return ollama
    except ImportError:
        logger.error("La librería 'ollama' no está instalada. Ejecuta 'pip install ollama' en tu venv.")
        sys.exit(1)

async def main():
    parser = argparse.ArgumentParser(
        description="Cliente CLI para interactuar con modelos de lenguaje de Ollama.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "-m", "--model", type=str,
        help="Nombre del modelo de Ollama a usar (ej. 'gemma3:4b', 'llama3.1:8b').\n"
             "Por defecto se usará el modelo configurado en config/config_prueba.yaml o 'llama3.1:8b'.")
    parser.add_argument(
        "-p", "--prompt", type=str, required=True,
        help="El prompt o pregunta para el modelo LLM.")
    parser.add_argument(
        "-s", "--system", type=str,
        help="El prompt del sistema para guiar el comportamiento del LLM.")
    parser.add_argument(
        "-t", "--temperature", type=float,
        help="Temperatura de muestreo (0.0 a 2.0). Valores más altos = más creatividad.")
    parser.add_argument(
        "-tk", "--top-k", type=int,
        help="Considera los top K tokens más probables en cada paso.")
    parser.add_argument(
        "-tp", "--top-p", type=float,
        help="Nucleus sampling: considera tokens cuya probabilidad acumulada sea <= top-p.")
    parser.add_argument(
        "-rp", "--repeat-penalty", type=float,
        help="Penalización por repetición (1.0 = sin penalización, >1.0 = penaliza).")
    parser.add_argument(
        "-np", "--num-predict", type=int,
        help="Máximo número de tokens a generar en la respuesta (-1 = ilimitado).")
    parser.add_argument(
        "-sd", "--seed", type=int,
        help="Semilla aleatoria para reproducibilidad.")
    parser.add_argument(
        "-st", "--stop", type=str, action='append',
        help="Secuencia(s) de parada. Se puede especificar múltiples veces."
    )
    parser.add_argument(
        "-nc", "--num-ctx", type=int,
        help="Tamaño de la ventana de contexto en tokens."
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="Habilita la salida detallada de depuración."
    )
    
    args = parser.parse_args()

    if args.verbose:
        logger.setLevel(logging.DEBUG)
        logger.debug("Modo detallado habilitado.")

    # Cargar configuración base de Ollama desde YAML
    ollama_yaml_config = load_ollama_config_from_yaml()
    
    # Determinar el modelo a usar
    model_to_use = args.model or ollama_yaml_config.get('model', 'llama3.1:8b')
    ollama_endpoint = ollama_yaml_config.get('endpoint', 'http://localhost:11434/v1')
    ollama_api_key = ollama_yaml_config.get('api_key', 'ollama')

    # Establecer variables de entorno para ollama-py client
    # El cliente Ollama espera la URL base sin /v1
    ollama_base_host = ollama_endpoint.rsplit('/v1', 1)[0] if ollama_endpoint.endswith('/v1') else ollama_endpoint
    os.environ['OLLAMA_HOST'] = ollama_base_host
    # Aunque ollama-py no siempre usa OLLAMA_API_KEY, Cognee lo hace, lo mantenemos consistente.
    os.environ['OLLAMA_API_KEY'] = ollama_api_key 
    
    logger.debug(f"Usando OLLAMA_HOST: {os.environ['OLLAMA_HOST']}")
    logger.debug(f"Modelo seleccionado: {model_to_use}")

    ollama = get_ollama_client_async()

    # Construir el diccionario de opciones para Ollama
    options = {}
    if args.temperature is not None: options['temperature'] = args.temperature
    if args.top_k is not None: options['top_k'] = args.top_k
    if args.top_p is not None: options['top_p'] = args.top_p
    if args.repeat_penalty is not None: options['repeat_penalty'] = args.repeat_penalty
    if args.num_predict is not None: options['num_predict'] = args.num_predict
    if args.seed is not None: options['seed'] = args.seed
    if args.stop is not None: options['stop'] = args.stop
    if args.num_ctx is not None: options['num_ctx'] = args.num_ctx
    elif 'num_ctx' in ollama_yaml_config: # Fallback to YAML if not provided via CLI
        options['num_ctx'] = ollama_yaml_config['num_ctx'] # Asumiendo que config_prueba.yaml podría tenerlo en llm_config
    if options:
        logger.debug(f"Opciones enviadas a Ollama: {options}")

    messages = []
    if args.system:
        messages.append({"role": "system", "content": args.system})
    messages.append({"role": "user", "content": args.prompt})

    logger.info(f"Enviando prompt al modelo '{model_to_use}'...")
    try:
        response = ollama.chat(
            model=model_to_use,
            messages=messages,
            options=options
        )
        # La respuesta de ollama.chat es un diccionario
        logger.debug(f"Respuesta completa de Ollama: {json.dumps(dict(response), indent=2)}")
        
        actual_response_content = response.get('message', {}).get('content', 'No content received.')
        print(f"\n--- Respuesta del Modelo ({model_to_use}) ---")
        print(actual_response_content)
        print(f"-----------------------------------------\n")

    except Exception as e:
        logger.error(f"Error al interactuar con Ollama: {e}")
        logger.error("Asegúrate de que el servidor de Ollama esté ejecutándose y el modelo esté descargado.")
        sys.exit(1)

if __name__ == "__main__":
    # Verificar que el script se ejecuta desde el directorio FINAL
    if os.path.basename(os.getcwd()) != "FINAL":
        logger.error(f"ERROR: Ejecuta este script desde el directorio 'FINAL/'. Actual: {os.getcwd()}")
        sys.exit(1)
        
    asyncio.run(main())
