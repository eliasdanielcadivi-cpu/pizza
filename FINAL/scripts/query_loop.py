import os
import yaml
import asyncio
import sys
import logging
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

# --- CONFIGURACIÓN DE RUTAS ---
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

# Desactivar logs ruidosos de Cognee para el chat
logging.getLogger("cognee").setLevel(logging.ERROR)
console = Console()

def cargar_config():
    with open(os.path.join(PROJECT_ROOT, "config/config_optimo.yaml"), "r") as f:
        return yaml.safe_load(f)

def configurar_entorno(config):
    # Replicar EXACTAMENTE las variables de la ingesta para leer la misma DB
    os.environ["LLM_PROVIDER"] = "ollama"
    os.environ["LLM_MODEL"] = config['llm_config']['model']
    os.environ["LLM_ENDPOINT"] = config['llm_config']['endpoint']
    os.environ["LLM_API_KEY"] = "ollama"
    
    os.environ["EMBEDDING_PROVIDER"] = config['embedding_config']['provider']
    os.environ["EMBEDDING_MODEL"] = config['embedding_config']['model']
    os.environ["EMBEDDING_DIMENSIONS"] = str(config['embedding_config']['dimensions'])
    os.environ["HUGGINGFACE_TOKENIZER"] = config['embedding_config']['huggingface_tokenizer']

    os.environ["GRAPH_DATABASE_PROVIDER"] = config['database_config']['graph_provider']
    os.environ["VECTOR_DB_PROVIDER"] = config['database_config']['vector_provider']

    db_root = os.path.join(PROJECT_ROOT, config['database_config']['root_path'])
    os.environ["SYSTEM_ROOT_DIRECTORY"] = db_root
    os.environ["COGNEE_TELEMETRY_OPT_OUT"] = "true"

async def consultar():
    config = cargar_config()
    configurar_entorno(config)
    
    import cognee
    from cognee.api.v1.search import SearchType

    console.print(Panel.fit(
        f"[bold green]🧠 Cerebro Cargado: {config['general']['dataset_name']}[/bold green]\n"
        f"Model: {config['llm_config']['model']} | DB: {config['database_config']['root_path']}",
        title="Cognee Query System"
    ))

    while True:
        try:
            pregunta = console.input("\n[bold cyan]Tú:[/bold cyan] ").strip()
            if pregunta.lower() in ['salir', 'exit', 'quit']:
                break
            if not pregunta:
                continue

            with console.status("[bold yellow]Pensando y buscando en el grafo...[/bold yellow]", spinner="dots"):
                
                # 1. Búsqueda de Contexto (Chunks/Insights)
                # Esto nos dice qué encontró Cognee en la base de datos relevante a la pregunta
                contexto_raw = await cognee.search(
                    query_text=pregunta,
                    query_type=SearchType.CHUNKS, # Trae los trozos de texto crudo
                    datasets=[config['general']['dataset_name']]
                )

                # 2. Generación de Respuesta (Graph RAG)
                # Esto usa el grafo + vectores para responder
                respuesta = await cognee.search(
                    query_text=pregunta,
                    query_type=SearchType.GRAPH_COMPLETION,
                    datasets=[config['general']['dataset_name']]
                )

            # --- MOSTRAR RESULTADOS ---
            
            # Mostrar Contexto Recuperado (Relevancia)
            if contexto_raw:
                console.print("\n[bold magenta]🔍 Contexto Recuperado (Evidencia):[/bold magenta]")
                for i, chunk in enumerate(contexto_raw[:2]): # Mostrar solo los 2 primeros para no saturar
                    # Cognee a veces devuelve objetos o diccionarios, intentamos extraer texto
                    texto_chunk = getattr(chunk, 'text', str(chunk))
                    console.print(f"[dim]Fragmento {i+1}: {texto_chunk[:200]}...[/dim]")
            else:
                console.print("\n[bold red]⚠️ No se encontró contexto relevante directo.[/bold red]")

            # Mostrar Respuesta del LLM
            console.print("\n[bold green]🤖 Cognee:[/bold green]")
            if isinstance(respuesta, list) and len(respuesta) > 0:
                console.print(Markdown(str(respuesta[0])))
            else:
                console.print(str(respuesta))
            
            print("-" * 50)

        except KeyboardInterrupt:
            break
        except Exception as e:
            console.print(f"[bold red]❌ Error:[/bold red] {e}")

if __name__ == "__main__":
    asyncio.run(consultar())
