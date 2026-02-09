import re
import json
import logging
import os

# Configuración
ORIGINAL_FILE = "../documentaci'on selecta.md"
INDEX_FILE = "../output/extracted_titles_index_v3.json"
REFACTORED_FILE = "../output/documentacion-selecta-lista_v3.md"
LOG_FILE = "temp/comprobacion_v3.log"

# Configuración del logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[
                        logging.FileHandler(LOG_FILE, mode='w'),
                        logging.StreamHandler()
                    ])

def extract_titles_from_markdown(file_path: str) -> list:
    """
    Extrae títulos de un archivo Markdown usando la misma lógica que extract_titles_v3.py.

    Args:
        file_path (str): Ruta al archivo Markdown.

    Returns:
        list: Lista de diccionarios con información de títulos.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        logging.error(f"Error: El archivo no fue encontrado: {file_path}")
        return []
    except Exception as e:
        logging.error(f"Error al leer el archivo {file_path}: {e}")
        return []

    titles = []
    header_pattern = re.compile(r'^(#{1,6})\s+(.+)$')

    for line_num, line in enumerate(lines, start=1):
        match = header_pattern.match(line.strip())
        if match:
            level = len(match.group(1))
            title_text = match.group(2).strip()
            
            # Para el archivo refactorizado, extraer addr del título
            addr = None
            if " " in title_text:
                potential_addr = title_text.split()[0]
                if re.match(r'^\d+\.\d+$', potential_addr):
                    addr = potential_addr
                    # Actualizar title_text sin la dirección
                    title_text = " ".join(title_text.split()[1:])
            
            titles.append({
                "addr": addr,
                "title": title_text,
                "line": line_num,
                "level": level
            })

    return titles

def verify_extraction_against_original(index_data: list, original_titles: list) -> bool:
    """
    Verifica que la extracción coincida con los títulos del archivo original.

    Args:
        index_data (list): Datos del índice JSON.
        original_titles (list): Títulos extraídos del archivo original.

    Returns:
        bool: True si la verificación pasa, False en caso contrario.
    """
    success = True
    logging.info("Iniciando verificación: índice vs archivo original")
    
    # Crear un mapa de línea a título para el original
    original_map = {}
    for title in original_titles:
        original_map[title['line']] = title
    
    for idx, entry in enumerate(index_data):
        line_num = entry['line']
        if line_num in original_map:
            orig_title = original_map[line_num]
            
            # Comparar level, title y line
            if (entry['level'] != orig_title['level'] or 
                entry['title'].strip() != orig_title['title'].strip() or
                entry['line'] != orig_title['line']):
                
                logging.error(f"Discrepancia en línea {line_num}:")
                logging.error(f"  Índice: level={entry['level']}, title='{entry['title']}', line={entry['line']}")
                logging.error(f"  Original: level={orig_title['level']}, title='{orig_title['title']}', line={orig_title['line']}")
                success = False
        else:
            logging.error(f"Línea {line_num} del índice no encontrada en el original")
            success = False
    
    if success:
        logging.info("✓ Verificación: índice vs archivo original PASADA")
    else:
        logging.error("✗ Verificación: índice vs archivo original FALLIDA")
    
    return success

def verify_refactored_document(index_data: list, refactored_titles: list) -> bool:
    """
    Verifica que el documento refactorizado contenga los títulos esperados.

    Args:
        index_data (list): Datos del índice JSON.
        refactored_titles (list): Títulos extraídos del archivo refactorizado.

    Returns:
        bool: True si la verificación pasa, False en caso contrario.
    """
    success = True
    logging.info("Iniciando verificación: documento refactorizado vs índice")
    
    # Crear un mapa de línea a título para el refactorizado
    refactored_map = {}
    for title in refactored_titles:
        refactored_map[title['line']] = title
    
    for idx, entry in enumerate(index_data):
        line_num = entry['line']
        if line_num in refactored_map:
            refact_title = refactored_map[line_num]
            
            # Comparar level, addr, title y line
            if (entry['level'] != refact_title['level'] or 
                entry['addr'] != refact_title['addr'] or
                entry['title'].strip() != refact_title['title'].strip() or
                entry['line'] != refact_title['line']):
                
                logging.error(f"Discrepancia en línea {line_num}:")
                logging.error(f"  Índice: level={entry['level']}, addr={entry['addr']}, title='{entry['title']}', line={entry['line']}")
                logging.error(f"  Refact.: level={refact_title['level']}, addr={refact_title['addr']}, title='{refact_title['title']}', line={refact_title['line']}")
                success = False
        else:
            logging.error(f"Línea {line_num} del índice no encontrada en el refactorizado")
            success = False
    
    if success:
        logging.info("✓ Verificación: documento refactorizado vs índice PASADA")
    else:
        logging.error("✗ Verificación: documento refactorizado vs índice FALLIDA")
    
    return success

def run_verification():
    """
    Ejecuta el proceso completo de verificación.
    """
    logging.info("Iniciando proceso de verificación v3")
    
    # Cargar el índice
    try:
        with open(INDEX_FILE, 'r', encoding='utf-8') as f:
            index_data = json.load(f)
        logging.info(f"Índice cargado: {len(index_data)} títulos")
    except Exception as e:
        logging.error(f"Error al cargar el índice: {e}")
        return False
    
    # Extraer títulos del archivo original
    original_titles = extract_titles_from_markdown(ORIGINAL_FILE)
    logging.info(f"Títulos extraídos del original: {len(original_titles)}")
    
    # Extraer títulos del archivo refactorizado
    refactored_titles = extract_titles_from_markdown(REFACTORED_FILE)
    logging.info(f"Títulos extraídos del refactorizado: {len(refactored_titles)}")
    
    # Realizar verificaciones
    extraction_ok = verify_extraction_against_original(index_data, original_titles)
    refactored_ok = verify_refactored_document(index_data, refactored_titles)
    
    # Resultado final
    overall_success = extraction_ok and refactored_ok
    
    if overall_success:
        logging.info("🎉 ¡Todas las verificaciones PASARON!")
        print("SUCCESS: Verificación completa - todos los chequeos pasaron")
    else:
        logging.error("💥 Algunas verificaciones FALLARON")
        print("FAILURE: Algunas verificaciones fallaron - revisar el log para detalles")
    
    return overall_success

if __name__ == "__main__":
    script_dir = os.path.dirname(__file__)
    ORIGINAL_FILE = os.path.join(script_dir, ORIGINAL_FILE)
    INDEX_FILE = os.path.join(script_dir, INDEX_FILE)
    REFACTORED_FILE = os.path.join(script_dir, REFACTORED_FILE)
    
    success = run_verification()
    exit(0 if success else 1)