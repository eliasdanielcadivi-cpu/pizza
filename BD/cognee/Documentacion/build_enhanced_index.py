#!/usr/bin/env python3
import os
import json
import re
import yaml
from pathlib import Path

# --- CONFIGURACIÓN ---
CONFIG_FILE = 'config.yaml'
OUTPUT_FILE = 'enhanced_index.json'

def load_config(config_path):
    """Carga el archivo YAML de configuración."""
    if not os.path.exists(config_path):
        return {}
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def is_excluded(path, config, base_path):
    """Determina si un archivo o carpeta debe ser ignorado."""
    if not config:
        return False
        
    path_obj = Path(path)
    # Calcular ruta relativa para comparar con config
    try:
        rel_path = str(path_obj.relative_to(Path(base_path)))
    except ValueError:
        rel_path = str(path_obj)
        
    basename = path_obj.name
    exclusions = config.get('exclusions', {})
    
    # 1. Excluir por nombre de archivo exacto
    if basename in exclusions.get('files', []):
        return True
        
    # 2. Excluir directorios
    if path_obj.is_dir():
        for excl_dir in exclusions.get('directories', []):
            # Coincidencia exacta o si es parte del path
            if basename == excl_dir or rel_path == excl_dir or rel_path.endswith(os.sep + excl_dir):
                return True

    # 3. Excluir rutas específicas
    for excl_path in exclusions.get('paths', []):
        # Normalizar rutas para evitar problemas de / vs \
        norm_excl = os.path.normpath(excl_path)
        if str(path_obj).endswith(norm_excl) or rel_path == norm_excl:
            return True

    return False

def parse_markdown_sections(file_path):
    """
    Lee un MD y extrae títulos.
    Retorna una lista plana de objetos: {addr, title, line}
    """
    sections = []
    
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
    except Exception as e:
        print(f"Error leyendo {file_path}: {e}")
        return []

    # Regex para detectar headers (# Titulo)
    header_pattern = re.compile(r'^(#{1,6})\s+(.+)$')
    
    # Contadores para cada nivel (H1, H2, H3...)
    # counters[1] es el contador de H1, counters[2] de H2, etc.
    counters = {}

    for line_num, line in enumerate(lines, start=1):
        match = header_pattern.match(line.strip())
        if match:
            level = len(match.group(1))
            title_text = match.group(2).strip()

            # Reiniciar contadores de niveles inferiores (hijos)
            # Si encuentro un H2, reinicio los contadores de H3, H4...
            for l in range(level + 1, 7):
                counters[l] = 0
            
            # Incrementar el contador del nivel actual
            counters[level] = counters.get(level, 0) + 1
            
            # Construir dirección: "Nivel.Posición"
            addr = f"{level}.{counters[level]}"

            sections.append({
                "addr": addr,
                "title": title_text,
                "line": line_num
            })
            
    return sections

def build_tree(directory, base_path, config):
    """Recorre recursivamente directorios para armar el árbol."""
    if is_excluded(directory, config, base_path):
        return None

    node = {
        "name": os.path.basename(directory),
        "path": os.path.relpath(directory, base_path),
        "type": "directory",
        "children": []
    }

    try:
        # Ordenar para consistencia
        items = sorted(os.listdir(directory))
    except PermissionError:
        return None

    for item in items:
        item_path = os.path.join(directory, item)
        
        if is_excluded(item_path, config, base_path):
            continue

        if os.path.isdir(item_path):
            child_node = build_tree(item_path, base_path, config)
            if child_node: # Solo añadir si no fue excluido o vacío
                node["children"].append(child_node)
        
        elif os.path.isfile(item_path):
            rel_path = os.path.relpath(item_path, base_path)
            file_node = {
                "name": item,
                "path": rel_path,
                "type": "file"
            }
            
            # Si es markdown, extraemos secciones
            if item.lower().endswith('.md'):
                sections = parse_markdown_sections(item_path)
                if sections:
                    file_node["sections"] = sections
            
            node["children"].append(file_node)

    return node

def compact_json_sections(json_str):
    """
    Toma un string JSON formateado verticalmente y colapsa
    los objetos dentro de "sections" a una sola línea.
    """
    # Patrón: Busca objetos JSON que tengan "addr", "title" y "line"
    # y elimina los saltos de línea y espacios extra dentro de ellos.
    
    def replacer(match):
        # match.group(0) es todo el objeto { ... } vertical
        content = match.group(0)
        # Reemplazar saltos de línea y múltiples espacios por un solo espacio
        compacted = re.sub(r'\s*\n\s*', ' ', content)
        # Limpiar espacios extra cerca de las llaves
        compacted = compacted.replace('{ ', '{').replace(' }', '}')
        # Añadir espacios bonitos estilo { "key": "val" }
        compacted = compacted.replace('{', '{ ').replace('}', ' }')
        return compacted

    # Regex explicada:
    # \{             -> Abre llave
    # \s+"addr":     -> Salto de linea, espacios, clave addr
    # .*?            -> Cualquier contenido (non-greedy)
    # "line": \d+    -> Clave line y numero
    # \s+\}          -> Salto de linea, espacios, cierra llave
    pattern = re.compile(r'\{\s+"addr": "[^"]+",\s+"title": ".*?",\s+"line": \d+\s+\}', re.DOTALL)
    
    return pattern.sub(replacer, json_str)

def main():
    # Directorio actual donde corre el script
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Cargar configuración
    config = load_config(os.path.join(current_dir, CONFIG_FILE))
    
    # Definir directorio raíz a escanear (asumiendo carpeta actual ".")
    # Puedes cambiar "." por "definitiva" si el script está fuera
    root_path = current_dir 
    
    print("Generando índice...")
    tree = build_tree(root_path, root_path, config)
    
    # 1. Generar JSON estándar (vertical)
    json_str = json.dumps(tree, indent=2, ensure_ascii=False)
    
    # 2. Aplicar la magia: compactar las secciones horizontalmente
    final_json = compact_json_sections(json_str)
    
    # Guardar
    out_path = os.path.join(current_dir, OUTPUT_FILE)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(final_json)
        
    print(f"¡Éxito! Índice guardado en: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
