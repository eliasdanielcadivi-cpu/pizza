import re
import json
import logging
import os

# Configuración
INPUT_FILE = "../documentaci'on selecta.md"
OUTPUT_INDEX_FILE = "../output/extracted_titles_index_v3.json"
LOG_FILE = "temp/extract_titles_v3.log"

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
        # This will skip empty headers like "## " or "###"
        if title_text:
            return level, title_text
        else:
            return None, None  # Empty header, treat as None
    return None, None

def is_empty_header(title_text):
    """Check if the header is effectively empty"""
    return title_text == ""

def get_context_around_line(lines, line_idx, context_size=3):
    """Get context around a specific line"""
    start_idx = max(0, line_idx - context_size)
    end_idx = min(len(lines), line_idx + context_size + 1)
    return lines[start_idx:end_idx]

def should_include_header(title_text, lines, line_idx):
    """Determine if a header should be included based on context"""
    # Since empty headers are now filtered out at the parsing stage,
    # all headers reaching this point have content and should be included
    return True

def infer_title_from_context(lines, line_num, context_size=3):
    """Try to infer a title from the context around an empty header"""
    context_lines = get_context_around_line(lines, line_num - 1, context_size)

    # Look for potential title content in the surrounding lines
    for i, ctx_line in enumerate(context_lines):
        actual_idx = (line_num - 1) - context_size + i  # Convert to 0-based index
        if actual_idx == line_num - 2:  # Skip the header line itself (0-based: line_num-1)
            continue

        # Look for the first non-empty line that might serve as a title
        stripped_line = ctx_line.strip()
        if stripped_line and not re.match(r'^#+\s*', stripped_line):  # Not a header line
            # If this looks like content that could be a title, use it
            potential_title = stripped_line[:50].strip()  # Take first 50 chars as potential title
            return potential_title

    return ""  # Return empty if no suitable title found

def parse_markdown_sections(file_path: str) -> list:
    """
    Lee un archivo Markdown y extrae títulos con su jerarquía numérica (addr)
    y número de línea, con un sistema de numeración corregido.
    - El número siempre empieza en 1 para cada nivel de header
    - Si se encuentra un header de nivel superior (menos #), se reinian los contadores inferiores
    - Se manejan adecuadamente los headers vacíos
    - Se ignora los # que estén dentro de bloques de código

    Args:
        file_path (str): La ruta al archivo Markdown.

    Returns:
        list: Una lista de objetos: {addr, title, line, level}.
    """
    logging.info(f"Iniciando la extracción de títulos v3 del archivo: {file_path}")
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

    # Variable para rastrear si estamos dentro de un bloque de código
    in_code_block = False

    for line_num, line in enumerate(lines, start=1):
        # Verificar si estamos entrando o saliendo de un bloque de código
        stripped_line = line.strip()
        if stripped_line.startswith('```'):
            in_code_block = not in_code_block
            continue  # Saltar líneas de inicio/fin de bloques de código

        # Si estamos dentro de un bloque de código, no procesar encabezados
        if in_code_block:
            continue

        level, title_text = get_header_info(line)

        if level is not None:  # Found a header
            # Check if this header should be included based on context
            include_header = should_include_header(title_text, lines, line_num - 1)

            # If the header is empty, try to infer a title from context
            if not title_text.strip() and include_header:
                inferred_title = infer_title_from_context(lines, line_num)
                if inferred_title:
                    title_text = inferred_title
                else:
                    # If we can't infer a title, skip this header
                    continue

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

    logging.info(f"Extracción de títulos v3 completada. Se encontraron {len(sections)} títulos.")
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