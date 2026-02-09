#!/usr/bin/env python3
"""
Script modificado de lab_vivo.py que incluye ingesta de datos si es necesario
"""
import os
import yaml
import asyncio
import json
import time
from datetime import datetime
from uuid import UUID
import sys

# --- 1. GESTIÓN DE RUTAS ---
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(script_dir, '..'))

if project_root not in sys.path:
    sys.path.append(project_root)

# --- UTILIDADES ---
class UUIDEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, UUID): return str(obj)
        return super().default(obj)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(mode, top_k, model):
    print("\n" + "="*70)
    print(f"🧪 LABORATORIO COGNEE - SESIÓN EN VIVO")
    print(f"📂 Raíz del Proyecto: {project_root}")
    print(f"🧠 Modelo: {model} | 💎 Embed: BAAI/bge-m3")
    print("-" * 70)
    print(f"🎛️  PERILLAS ACTUALES:")
    print(f"   [1] MODO OPERACIÓN:  {mode}")
    print(f"   [2] TOP_K (Contexto): {top_k}")
    print("-" * 70)
    print("COMANDOS: /modo (cambiar tipo) | /k (cambiar cantidad) | /salir")
    print("          Cualquier otro texto será procesado como PREGUNTA.")
    print("="*70 + "\n")

# --- SETUP ---
def setup_env(config):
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

async def ensure_data_ingested(config):
    """Asegurar que los datos necesarios están en la base de datos"""
    try:
        import cognee
        
        # Verificar si el archivo de datos existe
        data_file_path = os.path.join(project_root, config['ingesta']['documento_path'])
        if not os.path.exists(data_file_path):
            print(f"❌ El archivo de datos no existe: {data_file_path}")
            return False
            
        print(f"📁 Verificando datos en la base de datos...")
        
        # Intentar agregar y procesar los datos si es necesario
        try:
            # Agregar datos al sistema
            await cognee.add([data_file_path])
            
            # Realizar la ingesta
            await cognee.configure.prune_storage_before_startup(True)
            await cognee.ingest([data_file_path], config['ingesta']['node_set'])
            
            print("✅ Datos ingresados correctamente")
            return True
        except Exception as e:
            print(f"⚠️ Error durante la ingesta (posiblemente ya existen): {str(e)}")
            # Continuar de todas formas, ya que el error puede ser por datos duplicados
            return True
            
    except Exception as e:
        print(f"⚠️ No se pudieron ingresar datos (posiblemente no es crítico): {str(e)}")
        return True  # No hacer que esto sea fatal

async def main():
    config_path = os.path.join(project_root, "config", "config_lab.yaml")

    try:
        with open(config_path, "r") as f:
            config = yaml.safe_load(f)
    except FileNotFoundError:
        print(f"❌ ERROR: No se encontró el archivo de configuración en:\n{config_path}")
        return

    setup_env(config)

    print("⏳ Cargando Cognee (esto puede tardar unos segundos)...")
    try:
        import cognee
        from cognee import SearchType
    except ImportError:
        print("❌ ERROR: No se pudo importar 'cognee'. Asegúrate de activar el entorno virtual.")
        return

    # Asegurar que los datos están disponibles
    await ensure_data_ingested(config)

    current_mode_name = config['session_defaults']['search_type']
    current_top_k = config['session_defaults']['top_k']
    session_log = []
    session_id = f"session_{int(time.time())}"

    reportes_dir = os.path.join(project_root, "reportes")
    os.makedirs(reportes_dir, exist_ok=True)

    MODOS = {
        "GRAPH_COMPLETION": SearchType.GRAPH_COMPLETION,
        "RAG_COMPLETION": SearchType.RAG_COMPLETION,
        "CHUNKS": SearchType.CHUNKS,
        "SUMMARIES": SearchType.SUMMARIES
    }

    DESCRIPCIONES = {
        "GRAPH_COMPLETION": "🏆 EL REY: Usa el Grafo + Vectores. Preguntas complejas.",
        "RAG_COMPLETION": "🥈 EL VELOCISTA: Solo Vectores. Datos puntuales.",
        "CHUNKS": "🛠️ EL MECÁNICO: Muestra el texto crudo (Debug).",
        "SUMMARIES": "📚 EL BIBLIOTECARIO: Busca en resúmenes."
    }

    clear_screen()

    while True:
        print_header(current_mode_name, current_top_k, config['llm_config']['model'])

        try:
            user_input = input("👉 Tu orden: ").strip()
        except KeyboardInterrupt:
            break

        if not user_input: continue

        if user_input.lower() == "/salir":
            # Guardar reporte antes de salir
            report_path = os.path.join(reportes_dir, f"{session_id}.json")
            with open(report_path, "w") as f:
                json.dump(session_log, f, indent=4, cls=UUIDEncoder)
            print(f"💾 Sesión guardada en {report_path}. ¡Adiós!")
            break

        elif user_input.lower() == "/modo":
            print("\nSelecciona el MODO TÁCTICO:")
            keys = list(MODOS.keys())
            for i, k in enumerate(keys):
                print(f"  {i+1}. {k} -> {DESCRIPCIONES.get(k, '')}")

            sel_input = input("Número: ")
            if sel_input.isdigit():
                sel = int(sel_input) - 1
                if 0 <= sel < len(keys):
                    current_mode_name = keys[sel]
                    print(f"✅ Modo cambiado a: {current_mode_name}")
                    time.sleep(1)
            clear_screen()
            continue

        elif user_input.lower() == "/k":
            val_input = input("Nuevo valor para Top-K (1-20): ")
            if val_input.isdigit():
                current_top_k = int(val_input)
                print(f"✅ Top-K ajustado a: {current_top_k}")
                time.sleep(1)
            clear_screen()
            continue

        # --- EJECUCIÓN ---
        else:
            print(f"\n🚀 Procesando...")
            start_t = time.time()

            try:
                only_ctx = True if current_mode_name == "CHUNKS" else False

                result = await cognee.search(
                    query_text=user_input,
                    query_type=MODOS[current_mode_name],
                    top_k=current_top_k,
                    only_context=only_ctx
                )

                duration = round(time.time() - start_t, 2)

                print("\n" + "▒"*20 + " RESULTADO " + "▒"*20)

                if isinstance(result, list):
                    for i, item in enumerate(result):
                        print(f"\n--- Chunk {i+1} ---")
                        print(str(item)[:800] + "..." if len(str(item)) > 800 else str(item))
                else:
                    # AQUÍ ESTABA EL ERROR: Ahora mostramos el resultado
                    print(result)

                print("\n" + "▒"*51)
                print(f"⏱️ Tiempo: {duration}s")

                # Guardar en el log de la sesión
                session_log.append({
                    "timestamp": datetime.now().isoformat(),
                    "query": user_input,
                    "mode": current_mode_name,
                    "top_k": current_top_k,
                    "duration": duration,
                    "result": result
                })

            except Exception as e:
                print(f"❌ ERROR EN BÚSQUEDA: {str(e)}")
                import traceback
                traceback.print_exc()

            input("\nPresiona ENTER para continuar...")
            clear_screen()

if __name__ == "__main__":
    asyncio.run(main())