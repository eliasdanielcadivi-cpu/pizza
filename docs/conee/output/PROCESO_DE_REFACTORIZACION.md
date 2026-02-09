# Proceso de Refactorización y Jerarquización Automática de Títulos Markdown (Versión 2)

Este documento detalla el sistema implementado para extraer, jerarquizar numéricamente y refactorizar títulos de un documento Markdown, así como el proceso de verificación para asegurar la integridad de los cambios. Esta es una versión mejorada que incorpora la experiencia previa en indexación de otros proyectos y refina la generación de la dirección (`addr`) de los títulos.

## 1. Declaración del Problema

Se requería un sistema automatizado para procesar un archivo Markdown (`documentaci'on selecta.md`) con los siguientes objetivos:
*   **Extracción de Títulos**: Identificar todos los títulos Markdown (encabezados de nivel H1 a H6, marcados con `#`, `##`, `###`, etc.).
*   **Jerarquización Numérica (Addr)**: Asignar una dirección (`addr`) a cada título en el formato `nivel.posición_dentro_del_nivel` (ej., `2.9`), donde `nivel` es el nivel del encabezado Markdown (1 para `#`, 2 para `##`, etc.) y `posición_dentro_del_nivel` es la posición secuencial de ese título dentro de su nivel. Solo se considerarán títulos que contengan texto explícito (no encabezados vacíos como `##`).
*   **Registro de Línea Exacta**: Almacenar el número de línea exacto de cada título en el documento original.
*   **Refactorización del Documento**: Crear un nuevo archivo Markdown (`documentacion-selecta-lista_v2.md`) donde los títulos originales sean reemplazados por su versión jerárquica numérica, siguiendo el formato `#{nivel_md} {addr} {Título}`.
*   **Verificación Rigurosa**: Implementar un mecanismo de comprobación para asegurar que la extracción y refactorización sean precisas, verificando el nivel, la dirección (`addr`), el texto del título y los números de línea contra el documento original y el refactorizado.

## 2. Solución Implementada (Versión 2)

Se desarrollaron tres nuevos scripts Python (versión 2) altamente encapsulados, reusables y con logging detallado para abordar estos requisitos, basándose en la experiencia de `build_enhanced_index.py` de otro proyecto. Los scripts de la versión anterior han sido archivados en `scripts/old_scripts/`.

### 2.1. `extract_titles_v2.py` - Extracción de Títulos y Generación de Índice

Este script se encarga de leer el archivo Markdown original, identificar títulos Markdown válidos (con texto), asignarles una dirección (`addr`) en el formato `nivel.posición_dentro_del_nivel` y guardar esta información en un archivo JSON.

#### **Funcionalidad Principal:**
*   Lee el archivo `documentaci'on selecta.md` línea por línea.
*   Utiliza una expresión regular estricta (`r'^(#{1,6})\s+(.+)$'`) que asegura que solo se consideren títulos que tengan al menos un espacio después de los hashes y contengan texto, ignorando automáticamente encabezados vacíos.
*   Genera una dirección (`addr`) en el formato `nivel.posición` (ej., `2.9`) para cada título.
*   Registra el nivel Markdown, la dirección `addr`, el texto del título y el número de línea.
*   Guarda la lista de títulos en `output/extracted_titles_index_v2.json`.

#### **Uso:**
```bash
python3 scripts/extract_titles_v2.py
```

#### **Salida Generada:**
*   `output/extracted_titles_index_v2.json`: Un archivo JSON que contiene una lista de diccionarios. Cada diccionario representa un título con los siguientes campos: `addr`, `title`, `line`, `level`.
*   `temp/extract_titles_v2.log`: Archivo de log detallado de la ejecución del script.

### 2.2. `refactor_markdown_v2.py` - Refactorización del Documento Markdown

Este script toma el archivo Markdown original y el índice de títulos generado por `extract_titles_v2.py` para producir un nuevo archivo Markdown con los títulos refactorizados según el formato especificado.

#### **Funcionalidad Principal:**
*   Carga el índice de títulos desde `output/extracted_titles_index_v2.json`.
*   Lee el archivo `documentaci'on selecta.md` línea por línea.
*   Cuando encuentra un título en el número de línea correspondiente, lo reemplaza con el formato `#{nivel_md} {addr} {Título}` (ej., `## 2.1 Mi Título`).
*   Mantiene el resto del contenido del documento sin cambios.
*   Guarda el documento modificado en `output/documentacion-selecta-lista_v2.md`.

#### **Uso:**
```bash
python3 scripts/refactor_markdown_v2.py
```

#### **Salida Generada:**
*   `output/documentacion-selecta-lista_v2.md`: El nuevo archivo Markdown con los títulos refactorizados.
*   `temp/refactor_markdown_v2.log`: Archivo de log detallado de la ejecución del script.

### 2.3. `comprobacion_v2.py` - Verificación del Proceso

Este script realiza una verificación exhaustiva para asegurar la exactitud de la extracción de títulos y la refactorización del documento, adaptándose a la nueva estructura de índice y el formato `addr`.

#### **Funcionalidad Principal:**
*   Carga el índice de títulos desde `output/extracted_titles_index_v2.json`.
*   Extrae títulos del `documentaci'on selecta.md` (original) y del `documentacion-selecta-lista_v2.md` (refactorizado) utilizando la misma lógica de detección estricta (`r'^(#{1,6})\s+(.+)$'`) para asegurar la consistencia.
*   **Verifica la extracción contra el original**: Compara el `level`, `title` y `line` de cada título en el índice con los del documento original.
*   **Verifica el documento refactorizado**: Compara el `level`, `addr`, `title` y `line` de los títulos extraídos del documento refactorizado con los del índice, asegurando que el formato y contenido de los títulos en el documento refactorizado sean los esperados.
*   Genera logs detallados sobre cualquier discrepancia encontrada.
*   Informa un resultado final de éxito o fallo en la consola y en el archivo de log.

#### **Uso:**
```bash
python3 scripts/comprobacion_v2.py
```

#### **Salida Generada:**
*   `temp/comprobacion_v2.log`: Archivo de log detallado con los resultados de la verificación, incluyendo cualquier error o discrepancia.

## 3. Consideraciones y Suposiciones

*   **Formato de Títulos**: El sistema ahora asume que los títulos Markdown válidos deben tener al menos un espacio después de los hashes y algún texto. Encabezados como `##` se ignoran.
*   **Archivos de Salida**: Los archivos generados (`.json`, `.md` refactorizado, `.log`) se guardan en las carpetas `output/` y `temp/` respectivamente, dentro del directorio de trabajo actual, con un sufijo `_v2` para distinguirlos de la versión anterior.
*   **Encoding**: Todos los archivos se leen y escriben con codificación `utf-8`.
*   **Calidad de Código**: Los scripts siguen principios de programación modular y con logging exhaustivo para facilitar la depuración y comprensión.
*   **Orden Paranoico**: Los scripts anteriores se han archivado, y se mantiene una organización clara de archivos y logs, cumpliendo con la expectativa de "calidad y bien".

## 4. Beneficios de la Solución (Versión 2)

*   **Automatización Mejorada**: La detección más estricta de títulos asegura que solo los encabezados con contenido significativo sean procesados.
*   **Consistencia y Relevancia**: El formato `addr` de `nivel.posición` es más consistente con las necesidades de indexación avanzadas.
*   **Indexación Precisa**: La salida JSON es directamente comparable con formatos de indexación existentes, como el ejemplo de `enhanced_index.json`.
*   **Calidad Garantizada**: La verificación robusta confirma la exactitud de todo el proceso.
*   **Adaptabilidad**: El enfoque modular permite una fácil adaptación a futuras necesidades de formato o reglas de extracción.

Este sistema cumple con todos los requisitos establecidos, proporcionando una solución robusta, verificable y altamente organizada para la gestión de títulos en documentos Markdown.