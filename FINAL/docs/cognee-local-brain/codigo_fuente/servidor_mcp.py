import os
import json
import re
from mcp.server.fastmcp import FastMCP

# --- CONFIGURACIÓN ---
DOCS_ROOT = "/home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee"
INDEX_PATH = os.path.join(DOCS_ROOT, "enhanced_index.json")

mcp = FastMCP("cognee-local-brain")

# --- CARGA DEL ÍNDICE ---
try:
    with open(INDEX_PATH, 'r', encoding='utf-8') as f:
        FULL_INDEX = json.load(f)
except Exception:
    FULL_INDEX = {}

# --- MAPA COGNITIVO (Reglas de Asociación) ---
REGLAS_COGNITIVAS = {
    "api-reference": ["examples", "guides", "setup-configuration"],
    "core-concepts": ["examples", "api-reference"],
    "integrations": ["setup-configuration", "examples"],
    "dataset": ["api-reference/datasets", "core-concepts/building-blocks"],
    "vector": ["setup-configuration/vector-stores.md", "setup-configuration/community-maintained"],
    "qdrant": ["setup-configuration/community-maintained/qdrant.md"],
    "redis": ["setup-configuration/community-maintained/redis.md"],
    "graph": ["setup-configuration/graph-stores.md"]
}

# --- FUNCIONES AUXILIARES ---
def get_all_file_paths(node, paths_list):
    if node.get("type") == "file": paths_list.append(node["path"])
    if "children" in node:
        for child in node["children"]:
            if "cognee-cloud" in child["path"]: continue
            get_all_file_paths(child, paths_list)

ALL_FILES = []
get_all_file_paths(FULL_INDEX, ALL_FILES)

def find_node_by_path(node, target_path):
    if node.get("path") == target_path: return node
    if "children" in node:
        for child in node["children"]:
            found = find_node_by_path(child, target_path)
            if found: return found
    return None

def extract_fragment(ruta_archivo, id_seccion=None):
    full_path = os.path.join(DOCS_ROOT, ruta_archivo)
    if not os.path.exists(full_path): return f"[ERROR: No existe {ruta_archivo}]"

    try:
        with open(full_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        if not id_seccion:
            return f"\n--- DOCUMENTO: {ruta_archivo} (Resumen Inicial) ---\n" + "".join(lines[:25]) + "\n... [Sección no especificada, mostrando inicio]"

        node = find_node_by_path(FULL_INDEX, ruta_archivo)
        if not node or "sections" not in node:
            return "".join(lines[:50])

        target_sec = next((s for s in node["sections"] if s["addr"] == id_seccion), None)
        if not target_sec: return f"[ERROR: Sección {id_seccion} no hallada]"

        start_line = target_sec["line"] - 1
        sorted_sections = sorted(node["sections"], key=lambda x: x["line"])
        current_idx = sorted_sections.index(target_sec)
        
        end_line = sorted_sections[current_idx + 1]["line"] - 1 if current_idx + 1 < len(sorted_sections) else len(lines)
        
        content = "".join(lines[start_line:end_line])
        return f"\n>>> FUENTE: {ruta_archivo} | SECCIÓN: {id_seccion} ({target_sec['title']})\n{content}\n"

    except Exception as e:
        return f"[ERROR LECTURA: {str(e)}]"

# --- HERRAMIENTAS MCP (SEMÁNTICAS) ---

@mcp.tool()
def buscar_conceptos(consulta: str) -> str:
    """
    Motor de búsqueda difusa para localizar archivos en la documentación.
    
    Uso: Encuentra rutas de archivos basándose en palabras clave.
    Lógica: Divide la consulta en palabras, ignora conectores ("en", "el", "contexto") y busca coincidencias parciales en las rutas.
    
    Ejemplo: 
    Input: "configurar qdrant" -> Busca "configurar" OR "qdrant"
    Output: ["setup-configuration/community-maintained/qdrant.md", ...]
    """
    stop_words = {"en", "el", "la", "los", "las", "de", "del", "contexto", "sobre", "y", "o", "para", "como"}
    palabras = [p.lower() for p in consulta.split() if p.lower() not in stop_words and len(p) > 2]
    
    if not palabras: return "[]"

    results = set()
    for path in ALL_FILES:
        path_lower = path.lower()
        # Si alguna palabra clave fuerte está en el path, es candidato
        for p in palabras:
            if p in path_lower:
                results.add(path)
    
    return json.dumps(list(results)[:15], indent=2)

@mcp.tool()
def obtener_mapa_cognitivo(ruta_archivo: str) -> str:
    """
    Motor de inferencia relacional. Descubre conexiones ocultas.
    
    Uso: OBLIGATORIO tras encontrar un archivo con 'buscar_conceptos'.
    Propósito: Encuentra archivos relacionados (guías, ejemplos, configuración) que no están en la misma carpeta pero son vitales para el contexto.
    
    Ejemplo:
    Input: "api-reference/datasets/get.md"
    Output: ["examples/data-silos.md", "core-concepts/building-blocks/datapoints.md"]
    """
    relaciones = []
    # 1. Por reglas explícitas
    for key, targets in REGLAS_COGNITIVAS.items():
        if key in ruta_archivo:
            for t in targets:
                matches = [f for f in ALL_FILES if t in f]
                relaciones.extend(matches[:2])
    
    # 2. Por nombre base (hermanos conceptuales)
    base_name = os.path.basename(ruta_archivo).replace(".md", "").split("-")[0]
    if len(base_name) > 3:
        matches = [f for f in ALL_FILES if base_name in f and f != ruta_archivo]
        relaciones.extend(matches[:2])
    
    return json.dumps(list(set(relaciones)), indent=2)

@mcp.tool()
def leer_lote_quirurgico(objetivos_json: str) -> str:
    """
    Lector de precisión multi-documento. Extrae fragmentos exactos.
    
    Uso: Para leer el contenido real una vez tienes las rutas y secciones.
    Input: Un string JSON válido con una lista de objetos.
    
    Ejemplo Input:
    '[{"archivo": "ruta/al/doc.md", "seccion": "1.1"}, {"archivo": "ruta/otro.md", "seccion": null}]'
    """
    try:
        lista = json.loads(objetivos_json)
    except:
        return "Error: El input debe ser un JSON string válido. Ej: '[{\"archivo\": \"...\"}]'"

    resultado = ""
    for item in lista:
        archivo = item.get("archivo")
        seccion = item.get("seccion")
        if archivo:
            resultado += extract_fragment(archivo, seccion)
            resultado += "\n" + ("-"*40) + "\n"
    
    return resultado

if __name__ == "__main__":
    mcp.run()
