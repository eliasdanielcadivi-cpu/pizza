
import re
import json
import logging
import os

# Configuración
ORIGINAL_FILE = "../documentaci'on selecta.md"
REFACTORED_FILE = "../output/documentacion-selecta-lista_v2.md"
EXTRACTED_INDEX_FILE = "../output/extracted_titles_index_v2.json"
LOG_FILE = "temp/comprobacion_v2.log"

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

def get_titles_from_markdown(file_path: str, is_refactored: bool = False) -> list:
    """
    Extrae títulos directamente de un archivo Markdown para comparación.
    Adapta la extracción según si es el documento original o el refactorizado.
    """
    titles = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                # Regex para detectar headers (# Titulo) en el original
                # y para detectar #{level} {addr} {title} en el refactorizado
                
                match_md = None
                level = 0
                extracted_title_text = ""
                extracted_addr = ""

                if not is_refactored:
                    # Para el original, usamos la misma regex estricta que extract_titles_v2.py
                    pattern = re.compile(r'^(#{1,6})\s+(.+)$')
                    match_md = pattern.match(line.strip())
                    if match_md:
                        level = len(match_md.group(1))
                        extracted_title_text = match_md.group(2).strip()
                        # addr no es relevante para el original en esta verificación, pero se puede simular
                        # o simplemente no usarlo en la comparación, pero la estructura de retorno es común
                        extracted_addr = "" # No hay addr en el original
                else:
                    # Para el refactorizado, esperamos el formato #{level} {addr} {title}
                    pattern = re.compile(r'^(#{1,6})\s+([0-9\.]+)\s+(.+)$')
                    match_md = pattern.match(line.strip())
                    if match_md:
                        level = len(match_md.group(1))
                        extracted_addr = match_md.group(2).strip()
                        extracted_title_text = match_md.group(3).strip()
                
                if match_md and extracted_title_text: # Solo añadir si se encontró un título y tiene texto
                    titles.append({
                        'level': level,
                        'addr': extracted_addr,
                        'title': extracted_title_text,
                        'line': line_num
                    })
    except FileNotFoundError:
        logging.error(f"Error: El archivo no fue encontrado en la ruta: {file_path}")
    except Exception as e:
        logging.error(f"Ocurrió un error inesperado al extraer títulos de {file_path}: {e}")
    return titles


def verify_extraction_against_original(extracted_index: list, original_titles: list) -> bool:
    """
    Verifica que los títulos extraídos (del índice JSON) coincidan con los títulos del documento original.
    """
    logging.info("Iniciando verificación v2: Índice extraído vs. Documento original.")
    all_match = True

    if len(extracted_index) != len(original_titles):
        logging.error(f"Error de conteo: Índice extraído tiene {len(extracted_index)} títulos, original tiene {len(original_titles)}.")
        all_match = False
    
    min_len = min(len(extracted_index), len(original_titles))

    for i in range(min_len):
        extracted_item = extracted_index[i]
        original_item = original_titles[i]
        
        if extracted_item['level'] != original_item['level']:
            logging.error(f"DISCREPANCIA EN NIVEL (Índice vs Original): Línea {extracted_item['line']}. Original: {original_item['level']}, Extraído (Índice): {extracted_item['level']}. Título: '{extracted_item['title']}'")
            all_match = False
        
        if extracted_item['title'] != original_item['title']:
             logging.error(f"DISCREPANCIA EN TEXTO (Índice vs Original): Línea {extracted_item['line']}. Original: '{original_item['title']}', Extraído (Índice): '{extracted_item['title']}'.")
             all_match = False

        if extracted_item['line'] != original_item['line']:
            logging.error(f"DISCREPANCIA EN NÚMERO DE LÍNEA (Índice vs Original): Título: '{extracted_item['title']}'. Índice: {extracted_item['line']}, Original: {original_item['line']}.")
            all_match = False
    
    if len(extracted_index) > min_len:
        for i in range(min_len, len(extracted_index)):
            extracted_item = extracted_index[i]
            logging.error(f"Título extraído (índice) sin correspondencia en el original (excede longitud): Línea {extracted_item['line']}. Título: '{extracted_item['title']}'")
            all_match = False
    elif len(original_titles) > min_len:
        for i in range(min_len, len(original_titles)):
            original_item = original_titles[i]
            logging.error(f"Título original sin correspondencia en el índice extraído (excede longitud): Línea {original_item['line']}. Título: '{original_item['title']}'")
            all_match = False


    if all_match:
        logging.info("Verificación de extracción contra original: ¡ÉXITO! Todos los títulos coinciden.")
    else:
        logging.error("Verificación de extracción contra original: ¡FALLIDA! Se encontraron discrepancias.")
    return all_match


def verify_refactored_document(extracted_index: list, refactored_titles: list) -> bool:
    """
    Verifica que los títulos en el documento refactorizado sigan el formato esperado
    y que correspondan al índice extraído.
    """
    logging.info("Iniciando verificación v2: Documento refactorizado vs. Índice extraído.")
    all_match = True

    if len(extracted_index) != len(refactored_titles):
        logging.error(f"Error de conteo: Índice extraído tiene {len(extracted_index)} títulos, refactorizado tiene {len(refactored_titles)}.")
        all_match = False
    
    min_len = min(len(extracted_index), len(refactored_titles))

    for i in range(min_len):
        extracted_item = extracted_index[i]
        refactored_item = refactored_titles[i]
        
        # Comparar level, addr, title y line
        if extracted_item['level'] != refactored_item['level']:
            logging.error(f"DISCREPANCIA EN NIVEL (Índice vs Refactorizado): Línea {extracted_item['line']}. Extraído (Índice): {extracted_item['level']}, Refactorizado: {refactored_item['level']}. Título: '{extracted_item['title']}'")
            all_match = False

        if extracted_item['addr'] != refactored_item['addr']:
            logging.error(f"DISCREPANCIA EN ADDR (Índice vs Refactorizado): Línea {extracted_item['line']}. Extraído (Índice): '{extracted_item['addr']}', Refactorizado: '{refactored_item['addr']}'. Título: '{extracted_item['title']}'")
            all_match = False
        
        if extracted_item['title'] != refactored_item['title']:
            logging.error(f"DISCREPANCIA EN TEXTO DE TÍTULO (Índice vs Refactorizado): Línea {extracted_item['line']}. Extraído (Índice): '{extracted_item['title']}', Refactorizado: '{refactored_item['title']}'.")
            all_match = False
        
        if extracted_item['line'] != refactored_item['line']:
            logging.error(f"DISCREPANCIA EN NÚMERO DE LÍNEA (Índice vs Refactorizado): Título: '{extracted_item['title']}'. Índice: {extracted_item['line']}, Refactorizado: {refactored_item['line']}.")
            all_match = False
    
    if len(extracted_index) > min_len:
        for i in range(min_len, len(extracted_index)):
            extracted_item = extracted_index[i]
            logging.error(f"Título extraído (índice) sin correspondencia en el refactorizado (excede longitud): Línea {extracted_item['line']}. Título: '{extracted_item['title']}'")
            all_match = False
    elif len(refactored_titles) > min_len:
        for i in range(min_len, len(refactored_titles)):
            refactored_item = refactored_titles[i]
            logging.error(f"Título refactorizado sin correspondencia en el índice (excede longitud): Línea {refactored_item['line']}. Título: '{refactored_item['title']}'")
            all_match = False

    if all_match:
        logging.info("Verificación de documento refactorizado: ¡ÉXITO! Todos los títulos coinciden con el formato esperado.")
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
    extracted_index = load_titles_index(extracted_index_file_path)
    if not extracted_index:
        logging.critical("No se pudo cargar el índice de títulos v2. No se pueden realizar verificaciones.")
        overall_success = False
    else:
        # Extraer títulos del documento original para comparación
        original_titles_from_file = get_titles_from_markdown(original_file_path, is_refactored=False)
        if not original_titles_from_file:
            logging.critical("No se pudieron extraer títulos del documento original v2. No se pueden realizar verificaciones.")
            overall_success = False
        else:
            # Verificar la extracción contra el original
            if not verify_extraction_against_original(extracted_index, original_titles_from_file):
                overall_success = False
        
        # Extraer títulos del documento refactorizado para comparación
        refactored_titles_from_file = get_titles_from_markdown(refactored_file_path, is_refactored=True)
        if not refactored_titles_from_file:
            logging.critical("No se pudieron extraer títulos del documento refactorizado v2. No se pueden realizar verificaciones.")
            overall_success = False
        else:
            # Verificar el documento refactorizado
            if not verify_refactored_document(extracted_index, refactored_titles_from_file):
                overall_success = False
    
    if overall_success:
        logging.info("¡VERIFICACIÓN COMPLETA Y EXITOSA v2! Todos los pasos de refactorización son correctos.")
    else:
        logging.error("¡VERIFICACIÓN COMPLETA CON FALLOS v2! Se encontraron errores durante el proceso.")
