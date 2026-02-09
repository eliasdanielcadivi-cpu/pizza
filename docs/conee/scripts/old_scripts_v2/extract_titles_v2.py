import re
import json
import logging
import os

# Configuración
INPUT_FILE = "../documentaci'on selecta.md"
OUTPUT_INDEX_FILE = "../output/extracted_titles_index_v2.json"
LOG_FILE = "temp/extract_titles_v2.log" # Corrected path

# Configuración del logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[
                        logging.FileHandler(LOG_FILE, mode='w'),
                        logging.StreamHandler()
                    ])

def parse_markdown_sections(file_path: str) -> list:
    """
    Lee un archivo Markdown y extrae títulos con su jerarquía numérica (addr)
    y número de línea, similar a build_enhanced_index.py.
    Solo incluye títulos con texto real (no vacíos).

    Args:
        file_path (str): La ruta al archivo Markdown.

    Returns:
        list: Una lista de objetos: {addr, title, line, level}.
    """
    logging.info(f"Iniciando la extracción de títulos v2 del archivo: {file_path}")
    sections = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        logging.error(f"Error: El archivo no fue encontrado en la ruta: {file_path}")
        return []
    except Exception as e:
        logging.error(f"Ocurrió un error inesperado al leer el archivo {file_path}: {e}")
        return []

    # Regex para detectar headers (# Titulo). Requiere al menos un espacio y texto.
    header_pattern = re.compile(r'^(#{1,6})\s+(.+)$')
    
    # Contadores para cada nivel (H1, H2, H3...)
    counters = {l: 0 for l in range(1, 7)} # Inicializar todos los contadores a 0

    for line_num, line in enumerate(lines, start=1):
        match = header_pattern.match(line.strip())
        if match:
            level = len(match.group(1))
            title_text = match.group(2).strip()

            # Reiniciar contadores de niveles inferiores
            for l in range(level + 1, 7): # Soporte hasta H6
                counters[l] = 0
            
            # Incrementar el contador del nivel actual
            counters[level] += 1
            
            # Construir dirección: "Nivel.Posición"
            addr = f"{level}.{counters[level]}"
            
            logging.debug(f"Título encontrado: Nivel MD={level}, Texto='{title_text}', Addr='{addr}', Línea={line_num}")

            sections.append({
                "addr": addr,
                "title": title_text, 
                "line": line_num,
                "level": level # Añadir el nivel explícitamente
            })
            
    logging.info(f"Extracción de títulos v2 completada. Se encontraron {len(sections)} títulos.")
    return sections

def save_sections_to_json(sections: list, output_file: str):
    """
    Guarda la lista de secciones en un archivo JSON.

    Args:
        sections (list): La lista de diccionarios de secciones.
        output_file (str): La ruta al archivo JSON de salida.
    """
    try:
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(sections, f, indent=2, ensure_ascii=False) # Usar indent=2 para formato vertical legible
        logging.info(f"Secciones guardadas exitosamente en: {output_file}")
    except Exception as e:
        logging.error(f"Error al guardar las secciones en {output_file}: {e}")

if __name__ == "__main__":
    script_dir = os.path.dirname(__file__)
    input_file_path = os.path.join(script_dir, INPUT_FILE)
    output_index_file_path = os.path.join(script_dir, OUTPUT_INDEX_FILE)

    extracted_sections = parse_markdown_sections(input_file_path)

    if extracted_sections:
        save_sections_to_json(extracted_sections, output_index_file_path)
    else:
        logging.warning("No se extrajeron secciones. No se creará el archivo de índice JSON.")