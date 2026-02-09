import os
import sys
import yaml
import asyncio
from litellm import acompletion

# --- BUSCADOR DE RAÍZ ---
def encontrar_raiz():
    ruta_actual = os.path.abspath(os.path.dirname(__file__))
    while True:
        if os.path.exists(os.path.join(ruta_actual, "config")):
            return ruta_actual
        parent = os.path.dirname(ruta_actual)
        if parent == ruta_actual: raise Exception("❌ Raíz no encontrada")
        ruta_actual = parent

PROJECT_ROOT = encontrar_raiz()

def cargar_config():
    with open(os.path.join(PROJECT_ROOT, "config/config_optimo.yaml"), "r") as f:
        return yaml.safe_load(f)

async def test_connection():
    config = cargar_config()
    llm = config['llm_config']
    
    print(f"🧪 Probando conexión con:")
    print(f"   Provider: {llm['provider']}")
    print(f"   Model:    {llm['model']}")
    print(f"   Endpoint: {llm['endpoint']}")
    
    # Configurar entorno como lo hace Cognee
    os.environ["LLM_PROVIDER"] = llm['provider']
    os.environ["LLM_API_KEY"] = llm['api_key']
    
    try:
        # Intento directo sin tenacity
        response = await acompletion(
            model=f"{llm['provider']}/{llm['model']}" if llm['provider'] != 'openai' else llm['model'],
            messages=[{"role": "user", "content": "Hola, ¿estás activo?"}],
            api_base=llm['endpoint'],
            api_key=llm['api_key']
        )
        print("\n✅ ¡CONEXIÓN EXITOSA!")
        print(f"🤖 Respuesta: {response.choices[0].message.content}")
        
    except Exception as e:
        print("\n❌ FALLO DE CONEXIÓN:")
        print(f"   Tipo de error: {type(e).__name__}")
        print(f"   Mensaje: {str(e)}")
        print("\n💡 PISTA: Si el error es 404, el modelo no existe o el endpoint está mal.")
        print("💡 PISTA: Si es ConnectionRefused, Ollama no está corriendo.")

if __name__ == "__main__":
    asyncio.run(test_connection())
