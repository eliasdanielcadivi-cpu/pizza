import re
import json
import logging
import os

# Configuración
INPUT_FILE = "documentaci'on selecta.md"
INDEX_FILE = "output/extracted_titles_index_v4.json"
OUTPUT_FILE = "output/documentacion-selecta-lista_v4.md"
LOG_FILE = "temp/refactor_markdown_v4.log"

# Configuración del logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[
                        logging.FileHandler(LOG_FILE, mode='w'),
                        logging.StreamHandler()
                    ])

def load_title_index(index_file_path: str) -> dict:
    """
    Carga el índice de títulos desde un archivo JSON y crea un diccionario
    que mapea números de línea a información de título.

    Args:
        index_file_path (str): Ruta al archivo JSON con el índice de títulos.

    Returns:
        dict: Diccionario que mapea línea -> info del título.
    """
    try:
        with open(index_file_path, 'r', encoding='utf-8') as f:
            titles = json.load(f)
    except FileNotFoundError:
        logging.error(f"Error: El archivo de índice no fue encontrado en: {index_file_path}")
        return {}
    except Exception as e:
        logging.error(f"Error al cargar el índice de títulos: {e}")
        return {}

    # Crear un diccionario que mapea línea -> info del título
    line_to_title = {}
    for title_info in titles:
        line_num = title_info['line']
        line_to_title[line_num] = title_info

    logging.info(f"Índice de títulos cargado. Total de títulos: {len(titles)}")
    return line_to_title

def refactor_markdown(input_file_path: str, index_file_path: str, output_file_path: str):
    """
    Refactoriza un archivo Markdown usando un índice de títulos para reemplazar
    los encabezados originales con versiones numeradas jerárquicamente.

    Args:
        input_file_path (str): Ruta al archivo Markdown original.
        index_file_path (str): Ruta al archivo JSON con el índice de títulos.
        output_file_path (str): Ruta al archivo Markdown refactorizado.
    """
    logging.info(f"Iniciando refactorización v4: {input_file_path} -> {output_file_path}")
    
    # Cargar el índice de títulos
    line_to_title = load_title_index(index_file_path)
    if not line_to_title:
        logging.error("No se pudo cargar el índice de títulos. Cancelando refactorización.")
        return

    try:
        with open(input_file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        logging.error(f"Error: El archivo de entrada no fue encontrado: {input_file_path}")
        return
    except Exception as e:
        logging.error(f"Error al leer el archivo de entrada: {e}")
        return

    # Variable para rastrear si estamos dentro de un bloque de código
    in_code_block = False
    # Variable para rastrear encabezados vacíos
    empty_header_line = None
    processed_lines = []
    
    for line_num, line in enumerate(lines, start=1):
        # Verificar si estamos entrando o saliendo de un bloque de código
        stripped_line = line.strip()
        if stripped_line.startswith('```'):
            in_code_block = not in_code_block
            processed_lines.append(line)
            continue  # Mantener líneas de inicio/fin de bloques de código

        # Si estamos dentro de un bloque de código, mantener la línea original
        if in_code_block:
            processed_lines.append(line)
            continue

        # Verificar si es un encabezado vacío
        header_match = re.match(r'^(#{1,6})\s*$', stripped_line)
        if header_match:
            # Es un encabezado vacío, almacenarlo temporalmente
            empty_header_line = line_num
            # Saltar esta línea ya que será reemplazada por la línea siguiente
            continue

        # Si encontramos un encabezado vacío seguido de texto, usar el índice
        if empty_header_line is not None:
            # Verificar si esta línea está en el índice (como título reemplazado)
            if line_num in line_to_title:
                title_info = line_to_title[line_num]
                level = title_info['level']
                addr = title_info['addr']
                title_text = title_info['title']
                
                # Crear el nuevo encabezado con la dirección jerárquica
                hash_prefix = '#' * level
                new_header = f"{hash_prefix} {addr} {title_text}\n"
                processed_lines.append(new_header)
                
                logging.debug(f"Línea {line_num}: '{line.strip()}' -> '{new_header.strip()}'")
            else:
                # Si no está en el índice, mantener la línea original
                processed_lines.append(line)
            
            empty_header_line = None
            continue

        # Verificar si esta línea tiene un título en el índice
        if line_num in line_to_title:
            title_info = line_to_title[line_num]
            level = title_info['level']
            addr = title_info['addr']
            title_text = title_info['title']
            
            # Crear el nuevo encabezado con la dirección jerárquica
            hash_prefix = '#' * level
            new_header = f"{hash_prefix} {addr} {title_text}\n"
            processed_lines.append(new_header)
            
            logging.debug(f"Línea {line_num}: '{line.strip()}' -> '{new_header.strip()}'")
        else:
            # Mantener la línea original si no es un título indexado
            processed_lines.append(line)

    # Guardar el archivo refactorizado
    try:
        os.makedirs(os.path.dirname(output_file_path), exist_ok=True)
        with open(output_file_path, 'w', encoding='utf-8') as f:
            f.writelines(processed_lines)
        logging.info(f"Archivo refactorizado guardado en: {output_file_path}")
    except Exception as e:
        logging.error(f"Error al guardar el archivo refactorizado: {e}")

if __name__ == "__main__":
    script_dir = os.path.dirname(__file__)
    input_file_path = os.path.join(script_dir, INPUT_FILE)
    index_file_path = os.path.join(script_dir, INDEX_FILE)
    output_file_path = os.path.join(script_dir, OUTPUT_FILE)

    refactor_markdown(input_file_path, index_file_path, output_file_path)