import requests
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env.cognee.local
load_dotenv(os.path.join(os.path.dirname(__file__), '..', 'configs', '.env.cognee.local'))

# Prioridad de modelos de embeddings según el usuario
EMBEDDING_MODEL_PRIORITY = [
    {"name": "baai/bge-m3", "dimensions": 1024, "price": 0.00000001, "multilingual": True}, # Máxima calidad
    {"name": "nomic-ai/nomic-embed-text", "dimensions": 768, "price": 0.000000005, "multilingual": False}, # Buen balance, local con Ollama
    {"name": "sentence-transformers/all-minilm-l6-v2", "dimensions": 384, "price": 0.000000005, "multilingual": False}, # Ultra rápido, local con FastEmbed
    # Modelos OpenRouter adicionales de la lista original
    {"name": "thenlper/gte-large", "dimensions": 1024, "price": 0.00000001},
    {"name": "intfloat/e5-large-v2", "dimensions": 1024, "price": 0.00000001},
    {"name": "intfloat/multilingual-e5-large", "dimensions": 1024, "price": 0.00000001, "multilingual": True},
    {"name": "openai/text-embedding-3-small", "dimensions": 1536, "price": 0.00000002},
    {"name": "openai/text-embedding-3-large", "dimensions": 3072, "price": 0.00000013},
    {"name": "openai/text-embedding-ada-002", "dimensions": 1536, "price": 0.0000001},
    {"name": "qwen/qwen3-embedding-8b", "dimensions": 1024, "price": 0.00000001, "multilingual": True},
]

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "sk-or-v1-TU_CLAVE_DE_OPENROUTER") # Clave de OpenRouter
OPENROUTER_EMBEDDINGS_ENDPOINT = os.getenv("EMBEDDING_ENDPOINT_REMOTE", "https://openrouter.ai/api/v1/embeddings")

async def get_embeddings_from_openrouter(texts: list[str]) -> list[list[float]]:
    """
    Obtiene embeddings de texto utilizando la API de OpenRouter, probando modelos en orden de prioridad.
    """
    if not OPENROUTER_API_KEY or OPENROUTER_API_KEY == "sk-or-v1-TU_CLAVE_DE_OPENROUTER":
        raise ValueError("OPENROUTER_API_KEY no configurada o es la clave por defecto.")

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    embeddings_result = []

    for model_config in EMBEDDING_MODEL_PRIORITY:
        model_name = model_config["name"]
        print(f"Intentando obtener embeddings con el modelo OpenRouter: {model_name}...")
        payload = {
            "input": texts,
            "model": model_name
        }
        
        try:
            response = requests.post(OPENROUTER_EMBEDDINGS_ENDPOINT, json=payload, headers=headers, timeout=30)
            response.raise_for_status()  # Lanza excepción para códigos de estado 4xx/5xx

            data = response.json()
            if "data" in data and len(data["data"]) > 0:
                # Extraer solo los vectores de los embeddings
                model_embeddings = [d["embedding"] for d in data["data"]]
                print(f"  ✅ ÉXITO: Embeddings obtenidos con {model_name}. Dimensión: {len(model_embeddings[0])}")
                embeddings_result = model_embeddings
                break # Salir del bucle al encontrar el primer modelo funcional
            else:
                print(f"  - ADVERTENCIA: Respuesta vacía o inesperada del modelo {model_name}.")

        except requests.exceptions.HTTPError as http_err:
            print(f"  ❌ ERROR HTTP con {model_name}: {http_err} - {response.text}")
        except requests.exceptions.ConnectionError as conn_err:
            print(f"  ❌ ERROR de Conexión con {model_name}: {conn_err}")
        except requests.exceptions.Timeout as timeout_err:
            print(f"  ❌ ERROR de Tiempo de Espera con {model_name}: {timeout_err}")
        except Exception as e:
            print(f"  ❌ ERROR Inesperado con {model_name}: {e}")
    
    if not embeddings_result:
        raise RuntimeError("No se pudo obtener embeddings con ninguno de los modelos de OpenRouter prioritarios.")
    
    return embeddings_result

if __name__ == "__main__":
    async def test_run():
        os.environ["OPENROUTER_API_KEY"] = os.getenv("OPENROUTER_API_KEY", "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") # Usar clave real para prueba
        test_texts = ["Esto es un texto de prueba.", "Otro texto para generar embeddings."]
        try:
            embeddings = await get_embeddings_from_openrouter(test_texts)
            print(f"\nPrueba de OpenRouter Embeddings finalizada. Se obtuvieron {len(embeddings)} embeddings.")
            if embeddings:
                print(f"Primer embedding (primeros 5 valores): {embeddings[0][:5]}...")
        except Exception as e:
            print(f"Error en la prueba de OpenRouter Embeddings: {e}")
    asyncio.run(test_run())
