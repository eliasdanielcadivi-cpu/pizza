
import re
import json
import logging
import os

# Configuración
INPUT_FILE = "../documentaci'on selecta.md"
INPUT_INDEX_FILE = "../output/extracted_titles_index_v2.json"
OUTPUT_REFACTORED_FILE = "../output/documentacion-selecta-lista_v2.md"
LOG_FILE = "temp/refactor_markdown_v2.log"

# Configuración del logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[
                        logging.FileHandler(LOG_FILE, mode='w'),
                        logging.StreamHandler()
                    ])

def load_titles_index(file_path: str) -> list:
    """
    Carga el índice de títulos desde un archivo JSON.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            titles = json.load(f)
        logging.info(f"Índice de títulos v2 cargado exitosamente desde: {file_path}")
        return titles
    except FileNotFoundError:
        logging.error(f"Error: El archivo de índice no fue encontrado en la ruta: {file_path}")
        return []
    except json.JSONDecodeError:
        logging.error(f"Error: No se pudo decodificar el archivo JSON: {file_path}")
        return []
    except Exception as e:
        logging.error(f"Ocurrió un error inesperado al cargar el índice de títulos {file_path}: {e}")
        return []

def refactor_markdown_file(input_file: str, titles_index: list, output_file: str):
    """
    Refactoriza un archivo Markdown reemplazando los títulos originales
    con su versión numerada jerárquicamente (addr).

    Args:
        input_file (str): La ruta al archivo Markdown original.
        titles_index (list): Una lista de diccionarios de títulos con su nueva jerarquía.
        output_file (str): La ruta donde se guardará el archivo refactorizado.
    """
    logging.info(f"Iniciando la refactorización v2 del archivo: {input_file}")
    refactored_lines = []
    
    # Crear un diccionario para un acceso más rápido por número de línea
    titles_by_line = {item['line']: item for item in titles_index}

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                if line_num in titles_by_line:
                    title_info = titles_by_line[line_num]
                    # Formato deseado: #{nivel_md} {addr} {title}
                    new_title_line = f"{'#' * title_info['level']} {title_info['addr']} {title_info['title']}\n"
                    refactored_lines.append(new_title_line)
                    logging.debug(f"Línea {line_num}: Título '{title_info['title']}' refactorizado a '{new_title_line.strip()}'")
                else:
                    refactored_lines.append(line)
        
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f_out:
            f_out.writelines(refactored_lines)
        logging.info(f"Archivo Markdown refactorizado v2 guardado exitosamente en: {output_file}")

    except FileNotFoundError:
        logging.error(f"Error: El archivo de entrada no fue encontrado en la ruta: {input_file}")
    except Exception as e:
        logging.error(f"Ocurrió un error inesperado durante la refactorización v2: {e}")

if __name__ == "__main__":
    script_dir = os.path.dirname(__file__)
    input_file_path = os.path.join(script_dir, INPUT_FILE)
    input_index_file_path = os.path.join(script_dir, INPUT_INDEX_FILE)
    output_refactored_file_path = os.path.join(script_dir, OUTPUT_REFACTORED_FILE)

    titles_data = load_titles_index(input_index_file_path)

    if titles_data:
        refactor_markdown_file(input_file_path, titles_data, output_refactored_file_path)
    else:
        logging.error("No se pudo cargar el índice de títulos v2 o está vacío. La refactorización no se realizará.")
