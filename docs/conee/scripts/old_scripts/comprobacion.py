import re
import json
import logging
import os

# Configuración
ORIGINAL_FILE = "../documentaci'on selecta.md"
REFACTORED_FILE = "../output/documentacion-selecta-lista.md"
EXTRACTED_INDEX_FILE = "../output/extracted_titles_index.json"
LOG_FILE = "temp/comprobacion.log" # Corregido para apuntar a temp/ en la raíz del proyecto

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

def get_titles_from_markdown(file_path: str, is_refactored: bool = False) -> list:
    """
    Extrae títulos directamente de un archivo Markdown para comparación.
    Si is_refactored es True, no elimina el prefijo numérico de jerarquía del texto del título.
    """
    titles = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                match_md = re.match(r'^(#{1,6})\s*(.*)$', line.strip())
                if match_md:
                    markdown_level = len(match_md.group(1))
                    full_line_after_hash_and_space = match_md.group(2).strip()

                    title_only_text_for_comparison = ""
                    full_title_line_without_hashes_for_comparison = "" # This will be the content after markdown hashes

                    if not is_refactored:
                        # For ORIGINAL document: Clean any existing numeric prefixes
                        # We only care about non-empty titles for comparison against the index.
                        title_only_text_for_comparison = re.sub(r'^[0-9\.]+\s*', '', full_line_after_hash_and_space).strip()
                        full_title_line_without_hashes_for_comparison = title_only_text_for_comparison # For consistency

                        if not title_only_text_for_comparison: # Only add if title is not empty after cleaning
                            continue

                    else: # is_refactored is True
                        # For REFACTORED document: The title line will be in format "#{level} {numeric_hierarchy} {title_only_text}"
                        # We need to extract the "numeric_hierarchy title_only_text" part for full_title_line_without_hashes_for_comparison
                        # And just "title_only_text" for title_only_text_for_comparison.
                        
                        # Extract "numeric_hierarchy title_only_text"
                        full_title_line_without_hashes_for_comparison = full_line_after_hash_and_space
                        
                        # Extract "title_only_text" by removing the numeric hierarchy part
                        match_refactored_numeric_prefix = re.match(r'^([0-9\.]+)\s*(.*)$', full_line_after_hash_and_space)
                        if match_refactored_numeric_prefix:
                            title_only_text_for_comparison = match_refactored_numeric_prefix.group(2).strip()
                        else:
                            title_only_text_for_comparison = full_line_after_hash_and_space # Fallback if expected numeric prefix not found

                        # Filter out entries where the refactored title ended up being just numbers or truly empty
                        if not title_only_text_for_comparison and not re.match(r'^[0-9\.]+$', full_line_after_hash_and_space.strip()):
                             continue


                    titles.append({
                        'level': markdown_level,
                        'title_text_for_comparison': title_only_text_for_comparison, # Usado para comparar con title_only_text del índice
                        'full_title_line_without_hashes': full_title_line_without_hashes_for_comparison, # Usado para comparar el título completo refactorizado (sin hashes MD)
                        'raw_line': line.strip(),
                        'line_number': line_num
                    })
    except FileNotFoundError:
        logging.error(f"Error: El archivo no fue encontrado en la ruta: {file_path}")
    except Exception as e:
        logging.error(f"Ocurrió un error inesperado al extraer títulos de {file_path}: {e}")
    return titles

def verify_extraction_against_original(extracted_titles_index: list, original_titles: list) -> bool:
    """
    Verifica que los títulos extraídos (del índice JSON) coincidan con los títulos del documento original.
    """
    logging.info("Iniciando verificación: Índice extraído vs. Documento original.")
    all_match = True

    # Los títulos vacíos también son títulos válidos, por lo que no los filtramos.
    # El conteo debe ser exacto para todos los títulos.
    if len(extracted_titles_index) != len(original_titles):
        logging.error(f"Error de conteo: Índice extraído tiene {len(extracted_titles_index)} títulos, original tiene {len(original_titles)}.")
        all_match = False

    # Alinear los índices para la comparación. Esto asume que el orden de los títulos
    # en ambos documentos y el índice es consistente, lo cual debería ser si la
    # extracción y refactorización fueron correctas.
    min_len = min(len(extracted_titles_index), len(original_titles))

    for i in range(min_len):
        extracted_title = extracted_titles_index[i]
        original_title = original_titles[i]
        
        if extracted_title['level'] != original_title['level']:
            logging.error(f"DISCREPANCIA EN NIVEL (Índice vs Original): Línea {extracted_title['line_number']}. Original: {original_title['level']}, Extraído (Índice): {extracted_title['level']}. Texto: '{extracted_title['title_only_text']}'")
            all_match = False
        
        # Comparar title_only_text del índice con title_text_for_comparison del original
        if extracted_title['title_only_text'] != original_title['title_text_for_comparison']:
             logging.error(f"DISCREPANCIA EN TEXTO (Índice vs Original): Línea {extracted_title['line_number']}. Original: '{original_title['title_text_for_comparison']}', Extraído (Índice): '{extracted_title['title_only_text']}'.")
             all_match = False

        if extracted_title['line_number'] != original_title['line_number']:
            logging.error(f"DISCREPANCIA EN NÚMERO DE LÍNEA (Índice vs Original): Título: '{extracted_title['title_only_text']}'. Índice: {extracted_title['line_number']}, Original: {original_title['line_number']}.")
            all_match = False
    
    # Manejar si uno tiene más títulos que el otro después de la longitud mínima
    if len(extracted_titles_index) > min_len:
        for i in range(min_len, len(extracted_titles_index)):
            extracted_title = extracted_titles_index[i]
            logging.error(f"Título extraído (índice) sin correspondencia en el original (excede longitud): Línea {extracted_title['line_number']}. Texto: '{extracted_title['title_only_text']}'")
            all_match = False
    elif len(original_titles) > min_len:
        for i in range(min_len, len(original_titles)):
            original_title = original_titles[i]
            logging.error(f"Título original sin correspondencia en el índice extraído (excede longitud): Línea {original_title['line_number']}. Texto: '{original_title['title_text_for_comparison']}'")
            all_match = False

    if all_match:
        logging.info("Verificación de extracción contra original: ¡ÉXITO! Todos los títulos efectivos coinciden.")
    else:
        logging.error("Verificación de extracción contra original: ¡FALLIDA! Se encontraron discrepancias.")
    return all_match


def verify_refactored_document(extracted_titles_index: list, refactored_titles: list) -> bool:
    """
    Verifica que los títulos en el documento refactorizado sigan el formato esperado
    y que correspondan al índice extraído.
    """
    logging.info("Iniciando verificación: Documento refactorizado vs. Índice extraído.")
    all_match = True

    # Los títulos vacíos también son títulos válidos, por lo que no los filtramos.
    # El conteo debe ser exacto para todos los títulos.
    if len(extracted_titles_index) != len(refactored_titles):
        logging.error(f"Error de conteo: Índice extraído tiene {len(extracted_titles_index)} títulos, refactorizado tiene {len(refactored_titles)}.")
        all_match = False
    
    # Alinear los índices para la comparación.
    min_len = min(len(extracted_titles_index), len(refactored_titles))

    for i in range(min_len):
        extracted_title = extracted_titles_index[i]
        refactored_title = refactored_titles[i]
        
        # Construir el texto completo del título esperado en el documento refactorizado (sin los hashes MD)
        # El formato es "NUMERIC_HIERARCHY TITLE_ONLY_TEXT"
        expected_full_title_content = f"{extracted_title['numeric_hierarchy']} {extracted_title['title_only_text']}".strip()
        
        if refactored_title['full_title_line_without_hashes'] != expected_full_title_content:
            logging.error(f"DISCREPANCIA EN TEXTO DE TÍTULO REFACTORIZADO (Índice vs Refactorizado): Línea {extracted_title['line_number']}. Esperado: '{expected_full_title_content}', Encontrado: '{refactored_title['full_title_line_without_hashes']}'.")
            all_match = False
        
        if extracted_title['line_number'] != refactored_title['line_number']:
            logging.error(f"DISCREPANCIA EN NÚMERO DE LÍNEA (Índice vs Refactorizado): Título: '{extracted_title['title_only_text']}'. Índice: {extracted_title['line_number']}, Refactorizado: {refactored_title['line_number']}.")
            all_match = False
    
    # Manejar si uno tiene más títulos que el otro después de la longitud mínima
    if len(extracted_titles_index) > min_len:
        for i in range(min_len, len(extracted_titles_index)):
            extracted_title = extracted_titles_index[i]
            logging.error(f"Título del índice sin correspondencia en el refactorizado (excede longitud): Línea {extracted_title['line_number']}. Texto: '{extracted_title['title_only_text']}'")
            all_match = False
    elif len(refactored_titles) > min_len:
        for i in range(min_len, len(refactored_titles)):
            refactored_title = refactored_titles[i]
            logging.error(f"Título refactorizado sin correspondencia en el índice (excede longitud): Línea {refactored_title['line_number']}. Texto: '{refactored_title['full_title_line_without_hashes']}'")
            all_match = False

    if all_match:
        logging.info("Verificación de documento refactorizado: ¡ÉXITO! Todos los títulos efectivos coinciden con el formato esperado.")
    else:
        logging.error("Verificación de documento refactorizado: ¡FALLIDA! Se encontraron discrepancias.")
    return all_match

if __name__ == "__main__":
    script_dir = os.path.dirname(__file__)
    original_file_path = os.path.join(script_dir, ORIGINAL_FILE)
    refactored_file_path = os.path.join(script_dir, REFACTORED_FILE)
    extracted_index_file_path = os.path.join(script_dir, EXTRACTED_INDEX_FILE)

    overall_success = True

    # Cargar el índice de títulos extraídos
    extracted_titles = load_titles_index(extracted_index_file_path)
    if not extracted_titles:
        logging.critical("No se pudo cargar el índice de títulos. No se pueden realizar verificaciones.")
        overall_success = False
    else:
        # Extraer títulos del documento original para comparación
        original_titles_from_file = get_titles_from_markdown(original_file_path, is_refactored=False)
        if not original_titles_from_file:
            logging.critical("No se pudieron extraer títulos del documento original. No se pueden realizar verificaciones.")
            overall_success = False
        else:
            # Verificar la extracción contra el original
            if not verify_extraction_against_original(extracted_titles, original_titles_from_file):
                overall_success = False
        
        # Extraer títulos del documento refactorizado para comparación
        refactored_titles_from_file = get_titles_from_markdown(refactored_file_path, is_refactored=True)
        if not refactored_titles_from_file:
            logging.critical("No se pudieron extraer títulos del documento refactorizado. No se pueden realizar verificaciones.")
            overall_success = False
        else:
            # Verificar el documento refactorizado
            if not verify_refactored_document(extracted_titles, refactored_titles_from_file):
                overall_success = False
    
    if overall_success:
        logging.info("¡VERIFICACIÓN COMPLETA Y EXITOSA! Todos los pasos de refactorización son correctos.")
    else:
        logging.error("¡VERIFICACIÓN COMPLETA CON FALLOS! Se encontraron errores durante el proceso.")