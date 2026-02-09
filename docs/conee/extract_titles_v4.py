import re
import json
import logging
import os

# Configuración
INPUT_FILE = "documentaci'on selecta.md"
OUTPUT_INDEX_FILE = "output/extracted_titles_index_v4.json"
LOG_FILE = "temp/extract_titles_v4.log"

# Configuración del logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[
                        logging.FileHandler(LOG_FILE, mode='w'),
                        logging.StreamHandler()
                    ])

def get_header_info(line):
    """Extract header level and title from a line"""
    header_pattern = re.compile(r'^(#{1,6})\s*(.*?)\s*$')
    match = header_pattern.match(line.strip())
    if match:
        level = len(match.group(1))
        title_text = match.group(2).strip()
        # Only return header info if there's actual content after the # symbols
        if title_text:
            return level, title_text
        else:
            return None, None  # Empty header, treat as None
    return None, None

def should_include_header(title_text, lines, line_idx):
    """Determine if a header should be included based on context"""
    # Since empty headers are now filtered out at the parsing stage,
    # all headers reaching this point have content and should be included
    return True

def infer_title_from_context(lines, line_num, context_size=3):
    """Try to infer a title from the context around an empty header"""
    # This function is not used in the current implementation since we're
    # handling the pattern differently
    return ""

def parse_markdown_sections(file_path: str) -> list:
    """
    Lee un archivo Markdown y extrae títulos con su jerarquía numérica (addr)
    y número de línea, con un sistema de numeración corregido.
    - El número siempre empieza en 1 para cada nivel de header
    - Si se encuentra un header de nivel superior (menos #), se reinian los contadores inferiores
    - Se ignora los # que estén dentro de bloques de código
    - Se maneja el patrón donde después de un encabezado vacío sigue el título real en la siguiente línea

    Args:
        file_path (str): La ruta al archivo Markdown.

    Returns:
        list: Una lista de objetos: {addr, title, line, level}.
    """
    logging.info(f"Iniciando la extracción de títulos v4 del archivo: {file_path}")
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

    # Contadores para cada nivel (H1, H2, H3...)
    counters = {l: 0 for l in range(1, 7)}  # Inicializar todos los contadores a 0
    last_level = 0  # Track the previous header level to handle resets properly
    
    # Variables para rastrear si estamos dentro de un bloque de código
    in_code_block = False
    # Variable para rastrear encabezados vacíos
    empty_header_line = None
    empty_header_level = None

    for line_num, line in enumerate(lines, start=1):
        # Verificar si estamos entrando o saliendo de un bloque de código
        stripped_line = line.strip()
        if stripped_line.startswith('```'):
            in_code_block = not in_code_block
            continue  # Saltar líneas de inicio/fin de bloques de código
        
        # Si estamos dentro de un bloque de código, no procesar encabezados
        if in_code_block:
            continue
            
        # Verificar si es un encabezado vacío
        header_match = re.match(r'^(#{1,6})\s*$', stripped_line)
        if header_match:
            # Es un encabezado vacío, almacenarlo temporalmente
            empty_header_level = len(header_match.group(1))
            empty_header_line = line_num
            continue  # Saltar esta línea pero recordarla
        
        # Si encontramos un encabezado vacío seguido de texto, usar el texto como título
        if empty_header_line is not None:
            # Verificar si esta línea podría ser un título potencial
            if stripped_line and not stripped_line.startswith('#') and not stripped_line.startswith('['):
                # Esta línea parece ser el título que va con el encabezado vacío anterior
                level = empty_header_level
                title_text = stripped_line.strip()
                
                # Handle level reset when moving to a higher level (less #)
                if level < last_level:
                    # If we're going to a higher-level header (e.g., from ## to #), reset deeper levels
                    for l in range(level + 1, 7):
                        counters[l] = 0
                    # Also reset the current level counter to start fresh
                    counters[level] = 0

                # Increment the counter for the current level
                counters[level] += 1
                
                # Reset counters for all deeper levels to ensure proper sequencing
                for l in range(level + 1, 7):
                    counters[l] = 0
                
                # Build address: "Level.Position" - always start at 1 for each level after reset
                addr = f"{level}.{counters[level]}"
                
                logging.debug(f"Título encontrado (después de encabezado vacío): Nivel MD={level}, Texto='{title_text}', Addr='{addr}', Línea={line_num}")
                
                sections.append({
                    "addr": addr,
                    "title": title_text,
                    "line": line_num,
                    "level": level
                })
                
                last_level = level
                empty_header_line = None
                empty_header_level = None
                continue  # Pasar a la siguiente línea
        
        # Resetear la variable si no encontramos un título después de un encabezado vacío
        empty_header_line = None
        empty_header_level = None
        
        # Procesar encabezados normales
        level, title_text = get_header_info(line)
        
        if level is not None:  # Found a header
            # Check if this header should be included based on context
            include_header = should_include_header(title_text, lines, line_num - 1)
            
            if not include_header:
                continue
            
            # Handle level reset when moving to a higher level (less #)
            # If the current level is higher than the previous level (meaning we're going to a more significant heading),
            # reset the counters for deeper levels AND the current level if needed
            if level < last_level:
                # If we're going to a higher-level header (e.g., from ## to #), reset deeper levels
                for l in range(level + 1, 7):
                    counters[l] = 0
                # Also reset the current level counter to start fresh
                counters[level] = 0

            # Increment the counter for the current level
            counters[level] += 1
            
            # Reset counters for all deeper levels to ensure proper sequencing
            for l in range(level + 1, 7):
                counters[l] = 0
            
            # Build address: "Level.Position" - always start at 1 for each level after reset
            addr = f"{level}.{counters[level]}"
            
            logging.debug(f"Título encontrado: Nivel MD={level}, Texto='{title_text}', Addr='{addr}', Línea={line_num}")
            
            sections.append({
                "addr": addr,
                "title": title_text,
                "line": line_num,
                "level": level
            })
            
            last_level = level

    logging.info(f"Extracción de títulos v4 completada. Se encontraron {len(sections)} títulos.")
    return sections

def save_sections_to_json(sections: list, output_file: str):
    """
    Guarda la lista de secciones en un archivo JSON con formato optimizado.
    Cada registro se muestra horizontalmente, con otros elementos verticales.

    Args:
        sections (list): La lista de diccionarios de secciones.
        output_file (str): La ruta al archivo JSON de salida.
    """
    try:
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        
        # Custom JSON formatting to put record fields on one line
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('[\n')
            for i, section in enumerate(sections):
                # Properly escape quotes in the title to ensure valid JSON
                escaped_title = section["title"].replace('"', '\\"')
                # Format each section record on a single line
                record_str = f'  {{"addr": "{section["addr"]}", "title": "{escaped_title}", "line": {section["line"]}, "level": {section["level"]}}}'
                f.write(record_str)
                if i < len(sections) - 1:
                    f.write(',')
                f.write('\n')
            f.write(']\n')
        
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