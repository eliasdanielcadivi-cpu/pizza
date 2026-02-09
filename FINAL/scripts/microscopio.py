import os
import yaml
import asyncio
import sys
import time
import logging
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich import box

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

# Cargar Configuración
with open(os.path.join(PROJECT_ROOT, "config/config_optimo.yaml"), "r") as f:
    config_yaml = yaml.safe_load(f)

# --- LÓGICA DE PERFILES (CORRECCIÓN KEYERROR) ---
llm_config = config_yaml['llm_config']

# Detectar si usa estructura de perfiles o plana
if 'active_profile' in llm_config:
    perfil_nombre = llm_config['active_profile']
    perfil_datos = llm_config['profiles'][perfil_nombre]
    
    provider = perfil_datos['provider']
    model = perfil_datos['model']
    endpoint = perfil_datos['endpoint']
    api_key = perfil_datos['api_key']
else:
    # Fallback estructura antigua
    perfil_nombre = "default"
    provider = llm_config['provider']
    model = llm_config['model']
    endpoint = llm_config['endpoint']
    api_key = llm_config['api_key']

# --- CORRECCIÓN DEEPSEEK (LiteLLM) ---
# Si es deepseek, LiteLLM requiere el prefijo "deepseek/" y la variable DEEPSEEK_API_KEY
if "deepseek" in model and not model.startswith("deepseek/"):
    model = f"deepseek/{model}"
    os.environ["DEEPSEEK_API_KEY"] = api_key

# Inyectar variables de entorno
os.environ["LLM_PROVIDER"] = provider
os.environ["LLM_MODEL"] = model
os.environ["LLM_ENDPOINT"] = endpoint
os.environ["LLM_API_KEY"] = api_key

# Configuración de Embeddings y DB
os.environ["EMBEDDING_PROVIDER"] = config_yaml['embedding_config']['provider']
os.environ["EMBEDDING_MODEL"] = config_yaml['embedding_config']['model']
os.environ["EMBEDDING_DIMENSIONS"] = str(config_yaml['embedding_config']['dimensions'])
os.environ["HUGGINGFACE_TOKENIZER"] = config_yaml['embedding_config']['huggingface_tokenizer']
os.environ["GRAPH_DATABASE_PROVIDER"] = "kuzu"
os.environ["VECTOR_DB_PROVIDER"] = "lancedb"
os.environ["SYSTEM_ROOT_DIRECTORY"] = os.path.join(PROJECT_ROOT, config_yaml['database_config']['root_path'])
os.environ["COGNEE_TELEMETRY_OPT_OUT"] = "true"

# Silenciar logs
logging.getLogger("cognee").setLevel(logging.ERROR)
logging.getLogger("httpx").setLevel(logging.ERROR)
logging.getLogger("httpcore").setLevel(logging.ERROR)

console = Console()

# --- MODOS TÁCTICOS ---
MODOS = {
    "1": ("GRAPH_COMPLETION", "🏆 EL REY", "Grafo + Vectores (Lento, alto consumo)"),
    "2": ("RAG_COMPLETION", "🥈 EL VELOCISTA", "Solo Vectores (Rápido, bajo consumo)"),
    "3": ("CHUNKS", "🛠️ EL MECÁNICO", "Ver datos crudos (Debug instantáneo)"),
}

async def microscopio_analisis(pregunta, modo_key):
    import cognee
    from cognee.api.v1.search import SearchType
    
    modo_nombre, alias, _ = MODOS[modo_key]
    dataset = config_yaml['general']['dataset_name']
    search_type = getattr(SearchType, modo_nombre)

    # Ajuste táctico: Si es modo Grafo, reducimos el contexto para que no tarde tanto
    top_k = 5 if modo_key == "1" else 3

    start_total = time.time()
    
    # 1. FASE DE EVIDENCIA (Rápida)
    evidencia_items = []
    try:
        with console.status("[bold cyan]🔍 Buscando evidencia en LanceDB...[/bold cyan]", spinner="dots"):
            raw_chunks = await cognee.search(
                query_text=pregunta,
                query_type=SearchType.CHUNKS,
                datasets=[dataset],
                top_k=3
            )
            for chunk in raw_chunks:
                if isinstance(chunk, dict):
                    txt = chunk.get('text', str(chunk))
                else:
                    txt = getattr(chunk, 'text', str(chunk))
                evidencia_items.append(txt)
    except Exception as e:
        evidencia_items = [f"Error recuperando evidencia: {e}"]

    # 2. FASE DE RESPUESTA
    respuesta_texto = "N/A (Modo solo chunks)"
    
    if modo_key != "3":
        msg_status = f"[bold yellow]🧠 {alias} está pensando ({perfil_nombre})...[/bold yellow]"
        
        try:
            with console.status(msg_status, spinner="earth"):
                res = await cognee.search(
                    query_text=pregunta,
                    query_type=search_type,
                    datasets=[dataset],
                    top_k=top_k 
                )
                
                if isinstance(res, list) and res:
                    respuesta_texto = str(res[0])
                else:
                    respuesta_texto = str(res)
        except Exception as e:
            respuesta_texto = f"❌ Error generando respuesta: {e}"
    
    duracion = time.time() - start_total
    return respuesta_texto, evidencia_items, duracion, alias

def renderizar_dashboard(pregunta, respuesta, evidencia, duracion, alias):
    # 1. Tabla de Evidencia
    tabla_evidencia = Table(box=box.ROUNDED, show_header=True, header_style="bold magenta", expand=True)
    tabla_evidencia.add_column("#", style="dim", width=4)
    tabla_evidencia.add_column("Fragmento Recuperado (Chunk)", style="cyan")
    
    for i, texto in enumerate(evidencia):
        preview = texto[:200].replace('\n', ' ') + ("..." if len(texto) > 200 else "")
        tabla_evidencia.add_row(str(i+1), preview)

    # 2. Panel de Respuesta
    color_borde = "green" if "Error" not in respuesta else "red"
    panel_respuesta = Panel(
        Markdown(respuesta),
        title=f"[bold {color_borde}]🤖 Respuesta ({alias})[/bold {color_borde}]",
        subtitle=f"⏱️ Tiempo total: {duracion:.2f}s",
        border_style=color_borde,
        padding=(1, 2)
    )

    console.print("\n")
    console.rule(f"[bold blue]Resultados para: {pregunta}[/bold blue]")
    console.print(Panel(tabla_evidencia, title="[bold magenta]Base de Conocimiento (Vectores)[/bold magenta]", border_style="magenta"))
    console.print(panel_respuesta)
    console.print("\n")

async def ciclo_principal():
    # Importar cognee dentro del loop para asegurar configuración cargada
    import cognee 
    
    console.clear()
    console.print(Panel.fit(
        f"[bold white]🔬 MICROSCOPIO TÁCTICO v3[/bold white]\n"
        f"[dim]Perfil: {perfil_nombre.upper()} | Modelo: {model}[/dim]",
        style="blue"
    ))

    while True:
        console.print("[bold]Selecciona Lente:[/bold]")
        for k, v in MODOS.items():
            console.print(f"  [bold cyan]{k}[/bold cyan]. {v[1]} [dim]- {v[2]}[/dim]")
        
        modo = console.input("\nOpción [1]: ").strip() or "1"
        if modo not in MODOS:
            if modo.lower() in ['salir', 'exit']: break
            continue

        pregunta = console.input("[bold yellow]Tu Pregunta:[/bold yellow] ").strip()
        if not pregunta: continue
        if pregunta.lower() in ['salir', 'exit']: break

        try:
            res, ev, dur, alias = await microscopio_analisis(pregunta, modo)
            renderizar_dashboard(pregunta, res, ev, dur, alias)
        except KeyboardInterrupt:
            console.print("\n[yellow]Interrumpido por el usuario.[/yellow]")
            break
        except Exception as e:
            console.print(f"[bold red]💥 Error inesperado:[/bold red] {e}")

if __name__ == "__main__":
    asyncio.run(ciclo_principal())
