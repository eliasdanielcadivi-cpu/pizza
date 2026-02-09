
import re
import json
import logging
import os

# Configuración
INPUT_FILE = "../documentaci'on selecta.md"
OUTPUT_INDEX_FILE = "../output/extracted_titles_index.json"
LOG_FILE = "temp/extract_titles.log"

# Configuración del logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[
                        logging.FileHandler(LOG_FILE, mode='w'),
                        logging.StreamHandler()
                    ])

def extract_titles_from_markdown(file_path: str) -> list:
    """
    Extrae títulos de un archivo Markdown, asigna una jerarquía numérica
    y registra el número de línea.

    Args:
        file_path (str): La ruta al archivo Markdown.

    Returns:
        list: Una lista de diccionarios, cada uno representando un título
              con su nivel, texto original, jerarquía numérica y número de línea.
    """
    logging.info(f"Iniciando la extracción de títulos del archivo: {file_path}")
    titles_data = []
    current_hierarchy = [0] * 6  # Soporte hasta H6, ajusta si es necesario

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                # Expresión regular para encontrar títulos Markdown (hasta 6 niveles)
                match = re.match(r'^(#{1,6})\s*(.*)$', line.strip())
                if match:
                    markdown_level = len(match.group(1))
                    title_text = match.group(2).strip()
                    # Eliminar prefijos numéricos como "1)", "2.", "3.1 " del texto del título
                    title_text_cleaned = re.sub(r'^[0-9\.]+\s*', '', title_text).strip()

                    # Ajustar la jerarquía numérica
                    current_hierarchy[markdown_level - 1] += 1
                    for i in range(markdown_level, len(current_hierarchy)):
                        current_hierarchy[i] = 0

                    # Formatear la jerarquía numérica
                    numeric_hierarchy = ".".join(str(x) for x in current_hierarchy[:markdown_level] if x > 0)
                    
                    logging.debug(f"Título encontrado: Nivel MD={markdown_level}, Texto='{title_text}', Jerarquía='{numeric_hierarchy}', Línea={line_num}")

                    if title_text_cleaned: # Solo añadir si el título no está vacío después de la limpieza
                        titles_data.append({
                            'level': markdown_level,
                            'markdown_text': match.group(0),
                            'title_only_text': title_text_cleaned,
                            'numeric_hierarchy': numeric_hierarchy,
                            'line_number': line_num
                        })
    except FileNotFoundError:
        logging.error(f"Error: El archivo no fue encontrado en la ruta: {file_path}")
        return []
    except Exception as e:
        logging.error(f"Ocurrió un error inesperado al leer el archivo {file_path}: {e}")
        return []

    logging.info(f"Extracción de títulos completada. Se encontraron {len(titles_data)} títulos.")
    return titles_data

def save_titles_to_json(titles: list, output_file: str):
    """
    Guarda la lista de títulos en un archivo JSON.

    Args:
        titles (list): La lista de diccionarios de títulos.
        output_file (str): La ruta al archivo JSON de salida.
    """
    try:
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(titles, f, ensure_ascii=False, indent=4)
        logging.info(f"Títulos guardados exitosamente en: {output_file}")
    except Exception as e:
        logging.error(f"Error al guardar los títulos en {output_file}: {e}")

if __name__ == "__main__":
    script_dir = os.path.dirname(__file__)
    input_file_path = os.path.join(script_dir, INPUT_FILE)
    output_index_file_path = os.path.join(script_dir, OUTPUT_INDEX_FILE)

    extracted_titles = extract_titles_from_markdown(input_file_path)

    if extracted_titles:
        save_titles_to_json(extracted_titles, output_index_file_path)
    else:
        logging.warning("No se extrajeron títulos. No se creará el archivo de índice JSON.")

