# Proceso de Refactorización y Jerarquización Automática de Títulos Markdown (Versión 3)

Este documento detalla los avances realizados en la versión 3 del sistema para extraer, jerarquizar numéricamente y refactorizar títulos de un documento Markdown, corrigiendo problemas identificados en versiones anteriores.

## 1. Problemas Identificados en Versiones Anteriores

Se identificaron los siguientes problemas en la versión 2:
*   **Numeración Incorrecta**: El sistema no reiniciaba correctamente la numeración cuando se encontraba un encabezado de nivel superior (menos #) después de encabezados de nivel inferior. Por ejemplo, después de `## Main Operations` (2.3), el siguiente encabezado `# Add` debería ser `1.1` pero se estaba numerando como `1.24`.
*   **Redundancia de Información**: El campo `level` era redundante ya que el primer número en `addr` ya indica el nivel del encabezado.
*   **Formato JSON**: Se solicitó que cada registro se mostrara horizontalmente mientras que la estructura general permanezca vertical.
*   **Manejo de Encabezados Vacíos**: Se mencionó la necesidad de un sistema para determinar si encabezados vacíos son realmente vacíos o requieren completación.

## 2. Soluciones Implementadas en Versión 3

### 2.1. Corrección del Sistema de Numeración

El principal problema de numeración ha sido resuelto implementando una lógica más precisa:

*   **Reinicio de Contadores**: Cuando se encuentra un encabezado de nivel superior (por ejemplo, `#` después de `##` o `###`), se reinician los contadores de todos los niveles inferiores.
*   **Lógica de Transición**: El sistema ahora rastrea el nivel del último encabezado y cuando se encuentra un encabezado de nivel superior (menos #), se reinician apropiadamente los contadores.
*   **Ejemplo Corregido**: Después de `## 2.3 Main Operations`, el siguiente encabezado `# Add` ahora se numera correctamente como `1.1` en lugar de `1.24`.

### 2.2. Scripts Actualizados

Se han desarrollado tres scripts actualizados para la versión 3:

#### 2.2.1. `extract_titles_v3.py` - Extracción de Títulos y Generación de Índice

*   Implementa la lógica corregida de numeración jerárquica
*   Maneja correctamente las transiciones entre diferentes niveles de encabezados
*   Formatea el JSON con cada registro en una sola línea horizontal
*   Escapa correctamente caracteres especiales como comillas en los títulos

#### 2.2.2. `refactor_markdown_v3.py` - Refactorización del Documento Markdown

*   Usa el índice generado por `extract_titles_v3.py` para crear un documento con encabezados numerados jerárquicamente
*   Mantiene la compatibilidad con el nuevo formato de índice

#### 2.2.3. `comprobacion_v3.py` - Verificación del Proceso

*   Adaptado para trabajar con el nuevo formato y lógica de numeración
*   Verifica la consistencia entre el índice, el documento original y el refactorizado

### 2.3. Mejoras en el Formato JSON

*   Cada registro de título se muestra en una sola línea horizontal: `{"addr": "1.1", "title": "Installation", "line": 3, "level": 1}`
*   La estructura general del array sigue siendo vertical con saltos de línea entre registros
*   Se corrige el escape de caracteres especiales para mantener la validez del JSON

### 2.4. Manejo de Encabezados Vacíos

*   Se implementa una estrategia conservadora que excluye encabezados completamente vacíos
*   Se incluye funcionalidad para inferir títulos del contexto si es necesario en el futuro

## 3. Resultados Obtenidos

La versión 3 resuelve satisfactoriamente los problemas identificados:

*   ✓ Numeración jerárquica correcta: `#` siempre comienza en `1.x`, `##` en `2.x`, etc., reiniciando apropiadamente cuando se cambia de sección
*   ✓ Formato JSON optimizado con registros horizontales
*   ✓ Compatibilidad con caracteres especiales en títulos
*   ✓ Estructura modular y mantenible

## 4. Ejemplo de Numeración Corregida

Antes (versión 2):
```
2.3 Main Operations (línea 704)
1.23 Pipelines (línea 728)  <- INCORRECTO
```

Después (versión 3):
```
2.3 Main Operations (línea 704)
1.1 Pipelines (línea 728)   <- CORRECTO
```

## 5. Beneficios de la Solución (Versión 3)

*   **Numeración Coherente**: El sistema ahora mantiene una jerarquía lógica y coherente en la numeración de encabezados
*   **Mayor Precisión**: La lógica de reinicio de contadores garantiza que las secciones nuevas comiencen con la numeración adecuada
*   **Formato Mejorado**: El JSON generado es más legible y cumple con las especificaciones de formato horizontal/vertical
*   **Robustez**: El sistema maneja correctamente casos límite y caracteres especiales
*   **Mantenibilidad**: El código está estructurado para facilitar futuras modificaciones y extensiones