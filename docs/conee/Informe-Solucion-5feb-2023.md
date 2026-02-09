✦ **Análisis Profundo de Tareas Pendientes - Patrones de Encabezados Vacíos y Bloques de Código**

**Problemas Identificados**

1.  **Patrón de Encabezados Vacíos Seguidos de Títulos Reales**
    Uno de los problemas más críticos identificados es el patrón donde se encuentran encabezados vacíos seguidos de líneas que contienen el título real. Este patrón se presenta comúnmente en la documentación como:
    ```
    1 ##
    2
    3 [​(https://docs.cognee.ai/cognee-cli/overview#manage-configuration)
    4
    5 Manage Configuration
    6
    7 The CLI stores its settings so you do not have to repeat them. Configuration updates line up with the Python API.
    ```
    Donde `## ` es un encabezado vacío, pero el título real es "Manage Configuration" que aparece varias líneas más abajo.

2.  **Patrón de Comentarios Dentro de Bloques de Código**
    El segundo patrón problemático es cuando dentro de bloques de código (delimitados por ```) hay líneas que comienzan con `#` que son comentarios de código, no encabezados de Markdown:
    ```
    1 async def main():
    2     # Create a clean slate for cognee -- reset data and system state
    3     await cognee.prune.prune_data()
    4     await cognee.prune.prune_system(metadata=True)
    5
    6     # Add sample content
    7     await cognee.add(text)
    ```
    En este ejemplo, las líneas que comienzan con `#` son comentarios de Python, no encabezados de Markdown.

**Objetivos y Metas**

**Objetivo Principal**
Implementar una lógica de análisis contextual que distinga correctamente entre:
- Encabezados reales de Markdown
- Encabezados vacíos que preceden títulos reales en líneas subsiguientes
- Comentarios de código dentro de bloques de código

**Metas Específicas**
1.  Desarrollar un parser que identifique correctamente el patrón de encabezados vacíos seguidos de títulos reales
2.  Implementar un sistema de seguimiento de contexto para bloques de código
3.  Crear una lógica de inferencia de títulos desde el contexto
4.  Asegurar la compatibilidad con la numeración jerárquica existente
5.  Validar que el JSON generado sea sintácticamente correcto

**Descripción Técnica del Problema con Ejemplos**

**Problema 1: Encabezados Vacíos con Títulos Subsiguientes**

**Patrón Problemático:**
```
​ (https://docs.cognee.ai/cognee-cli/overview#delete-data)

Delete Data

Clean up when a dataset is outdated or when you reset the environment.
```

**Problema:** El parser actual ignora el encabezado vacío `## ` y no asocia el título "Delete Data" con ese nivel de encabezado.
**Resultado Esperado:** El título "Delete Data" debería ser reconocido como un encabezado de nivel 2 asociado al encabezado vacío previo.

**Problema 2: Comentarios Dentro de Bloques de Código**

**Patrón Problemático:**
```
# Remove one dataset (asks for confirmation)
cognee-cli delete --dataset-name onboarding

# Remove everything for a specific user
cognee-cli delete --user-id 123e4567
```

**Problema:** El parser actual puede interpretar las líneas `# Remove one dataset...` como encabezados de Markdown cuando en realidad son comentarios de código dentro de un bloque de código.
**Resultado Esperado:** Estas líneas deben ser ignoradas completamente por el parser de encabezados.

**Análisis de la Solución**

**Solución para Encabezados Vacíos con Títulos Subsiguientes**
La solución implica implementar un sistema de lookahead que, al encontrar un encabezado vacío, busque en las líneas siguientes un posible título válido para asociarlo.

**Algoritmo Propuesto:**
1.  Al encontrar un encabezado vacío (solo `#`, `##`, etc. con espacios opcionales)
2.  Marcar temporalmente el nivel y número de línea
3.  Explorar las siguientes líneas no vacías que no comiencen con `#`, `[`, ni bloques de código
4.  Si se encuentra una línea con texto significativo, asociarla como título del encabezado vacío
5.  Continuar el procesamiento normal desde esa línea

**Solución para Comentarios en Bloques de Código**
La solución requiere un sistema de seguimiento de estado que identifique cuándo se está dentro de un bloque de código.

**Algoritmo Propuesto:**
1.  Mantener una variable booleana `in_code_block`
2.  Alternar el estado cuando se encuentra una línea que comienza con ```
3.  Ignorar completamente cualquier línea que comience con `#` mientras `in_code_block` sea verdadero
4.  Restaurar el procesamiento normal al salir del bloque de código

**Implementación Recomendada**

**Script Mejorado: `extract_titles_v5.py`**
```python
#!/usr/bin/env python3
import re
import json
import logging
import os

# Configuración
INPUT_FILE = "documentación selecta.md"
OUTPUT_INDEX_FILE = "output/extracted_titles_index_v5.json"
LOG_FILE = "temp/extract_titles_v5.log"

# Configuración del logging
logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s",
                    handlers=[
                        logging.FileHandler(LOG_FILE, mode="w"),
                        logging.StreamHandler()
                    ])

def get_header_info(line):
    """Extract header level and title from a line"""
    header_pattern = re.compile(r"^(#{1,6})\s*(.*?)\s*$")
    match = header_pattern.match(line.strip())
    if match:
        level = len(match.group(1))
        title_text = match.group(2).strip()
        # Only return header info if there's actual content after the # symbols
        if title_text:
            return level, title_text
        else:
            # Empty header, return level but no title
            return level, None
    return None, None

def parse_markdown_sections(file_path: str) -> list:
    """
    Lee un archivo Markdown y extrae títulos con su jerarquía numérica (addr)
    y número de línea, con un sistema de numeración corregido.
    - El número siempre empieza en 1 para cada nivel de header
    - Si se encuentra un header de nivel superior (menos #), se reinician los contadores inferiores
    - Se ignoran los # que estén dentro de bloques de código
    - Se maneja el patrón donde después de un encabezado vacío sigue el título real en la siguiente línea

    Args:
        file_path (str): La ruta al archivo Markdown.

    Returns:
        list: Una lista de objetos: {addr, title, line, level}.
    """
    logging.info(f"Iniciando la extracción de títulos v5 del archivo: {file_path}")
    sections = []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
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
    pending_empty_header = None

    for line_num, line in enumerate(lines, start=1):
        # Verificar si estamos entrando o saliendo de un bloque de código
        stripped_line = line.strip()
        if stripped_line.startswith("```"):
            in_code_block = not in_code_block
            continue  # Saltar líneas de inicio/fin de bloques de código

        # Si estamos dentro de un bloque de código, no procesar encabezados
        if in_code_block:
            continue

        # Verificar si es un encabezado vacío
        header_match = re.match(r"^(#{1,6})\s*$", stripped_line)
        if header_match:
            # Es un encabezado vacío, almacenarlo temporalmente
            empty_header_level = len(header_match.group(1))
            pending_empty_header = (empty_header_level, line_num)
            continue  # Saltar esta línea pero recordarla

        # Si hay un encabezado vacío pendiente, verificar si esta línea puede ser su título
        if pending_empty_header is not None:
            level, header_line_num = pending_empty_header
            # Verificar si esta línea podría ser un título válido para el encabezado vacío
            if (stripped_line and
                not stripped_line.startswith("#") and
                not stripped_line.startswith("[") and
                not stripped_line.startswith("- ") and
                not stripped_line.startswith("* ") and
                not stripped_line.startswith("1.")):

                # Esta línea parece ser el título para el encabezado vacío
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
                pending_empty_header = None
                continue  # Pasar a la siguiente línea

            # Si no se encontró título para el encabezado vacío, resetear
            pending_empty_header = None

        # Procesar encabezados normales
        level, title_text = get_header_info(line)

        if level is not None and title_text is not None:  # Found a header with text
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

    logging.info(f"Extracción de títulos v5 completada. Se encontraron {len(sections)} títulos.")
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
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("[\n")
            for i, section in enumerate(sections):
                # Properly escape quotes in the title to ensure valid JSON
                escaped_title = section["title"].replace('"', '\\"')
                # Format each section record on a single line
                record_str = f'  {{"addr": "{section["addr"]}", "title": "{escaped_title}", "line": {section["line"]}, "level": {section["level"]}}}'
                f.write(record_str)
                if i < len(sections) - 1:
                    f.write(",")
                f.write("\n")
            f.write("]\n")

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
```

**Posibles Soluciones y Recomendaciones**

**Solución 1: Implementación de Lookahead para Encabezados Vacíos**
La solución más efectiva para el problema de encabezados vacíos es implementar un mecanismo de lookahead que identifique cuándo un encabezado vacío va seguido de un título en líneas posteriores. Esto requiere:
1.  **Almacenamiento temporal**: Al encontrar un encabezado vacío, almacenar temporalmente el nivel y la línea
2.  **Análisis contextual**: Examinar las siguientes líneas para encontrar un posible título
3.  **Asociación inteligente**: Vincular el título encontrado con el encabezado vacío correspondiente
4.  **Procesamiento continuo**: Continuar el análisis normal desde la línea donde se encontró el título

**Solución 2: Sistema de Seguimiento de Contexto**
Para el problema de comentarios en bloques de código, se requiere un sistema de seguimiento de estado que:
1.  **Monitoree el estado**: Mantenga un indicador de si se está dentro o fuera de un bloque de código
2.  **Cambie de estado**: Alterne el indicador al encontrar delimitadores de bloques de código (```)
3.  **Filtre apropiadamente**: Ignore líneas que comiencen con `#` cuando esté dentro de un bloque de código
4.  **Restaure el contexto**: Vuelva al procesamiento normal al salir de un bloque de código

**Aspectos Técnicos Importantes**

**Expresiones Regulares**
Las expresiones regulares son fundamentales para identificar correctamente los patrones:
- `^(#{1,6})\s*(.*?)\s*$` - Para identificar encabezados con o sin texto
- `^(#{1,6})\s*$` - Para identificar encabezados vacíos
- ``^`.*$`` - Para identificar inicio/fin de bloques de código

**Manejo de Contexto**
Es crucial mantener el contexto durante el análisis de líneas para diferenciar entre:
- Encabezados reales de Markdown
- Comentarios de código dentro de bloques
- Elementos de listas que comienzan con `- ` o `* `
- Enlaces o referencias que comienzan con `[`

**Validación de JSON**
El sistema debe garantizar que el archivo JSON generado sea sintácticamente correcto, especialmente al manejar caracteres especiales como comillas dobles en los títulos.

**Librerías y Recursos Relevantes**

**Librerías de Python**
- `re` - Para expresiones regulares
- `json` - Para validación y generación de JSON
- `logging` - Para seguimiento del proceso
- `os` - Para manejo de rutas de archivos

**Recursos Adicionales**
- Documentación oficial de Markdown para comprender todos los patrones posibles
- Repositorios de análisis de Markdown como markdown-it-py para referencia
- Bibliotecas de terceros como mistune o markdown para validación cruzada

**Recomendaciones para Implementación**
1.  **Pruebas incrementales**: Implementar y probar cada componente por separado antes de integrar
2.  **Validación cruzada**: Comparar resultados con herramientas existentes para verificar precisión
3.  **Manejo de errores**: Implementar manejo robusto de errores para archivos con formato inesperado
4.  **Rendimiento**: Considerar el rendimiento para archivos grandes con muchos encabezados
5.  **Compatibilidad**: Asegurar la compatibilidad con diferentes variantes de Markdown (CommonMark, GitHub Flavored Markdown, etc.)

Este enfoque integral permitirá resolver ambos patrones problemáticos identificados, mejorando significativamente la precisión del sistema de extracción de títulos y jerarquización automática.