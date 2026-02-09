
import re
import json
import logging
import os

# Configuración
INPUT_FILE = "../documentaci'on selecta.md"
INPUT_INDEX_FILE = "../output/extracted_titles_index.json"
OUTPUT_REFACTORED_FILE = "../output/documentacion-selecta-lista.md"
LOG_FILE = "temp/refactor_markdown.log"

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

    Args:
        file_path (str): La ruta al archivo JSON de índice.

    Returns:
        list: Una lista de diccionarios de títulos.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            titles = json.load(f)
        logging.info(f"Índice de títulos cargado exitosamente desde: {file_path}")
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
    con su versión numerada jerárquicamente.

    Args:
        input_file (str): La ruta al archivo Markdown original.
        titles_index (list): Una lista de diccionarios de títulos con su nueva jerarquía.
        output_file (str): La ruta donde se guardará el archivo refactorizado.
    """
    logging.info(f"Iniciando la refactorización del archivo: {input_file}")
    refactored_lines = []
    current_title_index = 0

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                if current_title_index < len(titles_index) and \
                   titles_index[current_title_index]['line_number'] == line_num:
                    
                    title_info = titles_index[current_title_index]
                    # Formato deseado: "### 3.8 Título"
                    # Aseguramos que el nivel markdown se mantiene (ej. ##, ###)
                    # y añadimos la jerarquía numérica
                    new_title_line = f"{ '#' * title_info['level']} {title_info['numeric_hierarchy']} {title_info['title_only_text']}\n"
                    refactored_lines.append(new_title_line)
                    logging.debug(f"Línea {line_num}: Título '{title_info['title_only_text']}' refactorizado a '{new_title_line.strip()}'")
                    current_title_index += 1
                else:
                    refactored_lines.append(line)
        
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f_out:
            f_out.writelines(refactored_lines)
        logging.info(f"Archivo Markdown refactorizado guardado exitosamente en: {output_file}")

    except FileNotFoundError:
        logging.error(f"Error: El archivo de entrada no fue encontrado en la ruta: {input_file}")
    except Exception as e:
        logging.error(f"Ocurrió un error inesperado durante la refactorización: {e}")

if __name__ == "__main__":
    script_dir = os.path.dirname(__file__)
    input_file_path = os.path.join(script_dir, INPUT_FILE)
    input_index_file_path = os.path.join(script_dir, INPUT_INDEX_FILE)
    output_refactored_file_path = os.path.join(script_dir, OUTPUT_REFACTORED_FILE)

    titles_data = load_titles_index(input_index_file_path)

    if titles_data:
        refactor_markdown_file(input_file_path, titles_data, output_refactored_file_path)
    else:
        logging.error("No se pudo cargar el índice de títulos o está vacío. La refactorización no se realizará.")
