# Herramientas de Consulta de Documentación Cognee

Este directorio contiene herramientas especializadas para consultar eficientemente la documentación de Cognee utilizando un índice jerárquico con información de números de línea. Estas herramientas permiten a las IA extraer fragmentos específicos de documentos Markdown sin necesidad de leer archivos completos, lo que ahorra tokens y mejora la precisión de la recuperación de información.

## Descripción General

Las herramientas en esta carpeta están diseñadas para trabajar con el archivo `enhanced_index.json`, que contiene una estructura jerárquica completa de la documentación de Cognee. El índice incluye:

- Rutas de directorios y archivos
- Títulos de secciones con su nivel de encabezado (1#, 2## 3###, etc.)
- Posiciones exactas de los títulos en la jerarquía (por ejemplo, 2.1 es el primer subtítulo de segundo nivel)
- Números de línea exactos donde aparecen los títulos en los documentos

## Archivo de Índice

El archivo de índice principal es:
`/home/daniel/tron/programas/ProyectoPizza/BD/cognee/Documentacion/definitiva/enhanced_index.json`

Este archivo fue generado por el script:
`/home/daniel/tron/programas/ProyectoPizza/BD/cognee/Documentacion/definitiva/Creador-de-Indice/build_enhanced_index.py`

## **IMPORTANTE**

El archivo enhanced_index.json` lo crea build_enhanced_index en la carpeta local al script Creador-de-Indice, pero las rutas son relativas a la documentación en `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/Documentacion/definitiva/ el script existe en `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/Documentacion/definitiva/ porque se copió manualmente desde un lado a otro tenga en cuanta esto para el cálculo de las rutas relativas.

## Funcionalidades Clave

### 1. Consulta de Fragmentos por Línea
- Extrae fragmentos específicos de documentos Markdown usando números de línea
- Permite la extracción precisa de secciones sin leer archivos completos
- Ahorra tokens al evitar la lectura innecesaria de contenido irrelevante

### 2. Modos de Consulta
- **Consulta única**: Recupera un fragmento específico de un documento
- **Consulta por lotes**: Recupera múltiples fragmentos de uno o más documentos simultáneamente
- **Consulta jerárquica**: Recupera secciones basadas en la estructura de encabezados (1#, 2##, 3###, etc.)

### 3. Identificación de Secciones
Los títulos en el índice se identifican con notación decimal que indica:
- El nivel del encabezado (antes del punto)
- La posición ordinal dentro de ese nivel (después del punto)

Por ejemplo:
- `1.1` = Primer encabezado de nivel 1 en el documento
- `2.1` = Primer subtítulo (encabezado ##) bajo un encabezado de nivel superior
- `3.8` = Octavo subtítulo de nivel 3 (encabezado ###) en la jerarquía

Cada entrada también incluye el número de línea exacto donde aparece el título en el documento fuente.

## Scripts Disponibles

### `query_documentation.py`
Script principal para realizar consultas a la documentación. Permite:
- Buscar secciones por título o ruta
- Extraer fragmentos por número de línea
- Realizar consultas por lotes

### `batch_query.py`
Herramienta para realizar consultas complejas que combinan múltiples fragmentos de diferentes documentos.

### `advanced_queries.py`
Herramientas avanzadas para consultas complejas como rangos de secciones, contenido jerárquico, etc.

### `utils.py`
Funciones auxiliares para manipular el índice y procesar los documentos.

## Uso

### Consulta Simple
```python
from z_herramientas.query_documentation import get_section_content

# Obtener una sección específica por su dirección en el índice
content = get_section_content("api-reference.add.add.md", "2.1")
print(content)
```

### Consulta por Lotes
```python
from z_herramientas.batch_query import get_multiple_sections

# Obtener múltiples secciones de diferentes documentos
sections = [
    ("api-reference.add.add.md", "2.1"),
    ("api-reference.search.search.md", "1.1"),
    ("core-concepts.overview.md", "3.2")
]
contents = get_multiple_sections(sections)
```

## Beneficios

- **Eficiencia de Tokens**: Al extraer solo los fragmentos necesarios, se minimiza el uso de tokens en aplicaciones de IA
- **Precisión**: La identificación exacta por número de línea garantiza la recuperación precisa de contenido
- **Escalabilidad**: Las consultas pueden abarcar múltiples documentos y secciones de manera eficiente
- **Mantenibilidad**: El sistema se adapta automáticamente a cambios en la estructura de la documentación

## Configuración

Asegúrese de que los siguientes archivos estén disponibles:

1. `enhanced_index.json` - El archivo de índice generado
2. La estructura completa de la documentación de Cognee
3. Dependencias de Python especificadas en `requirements.txt`

## Notas Importantes

- El número de línea asociado con cada título permite a las IA "picar" los documentos y extraer fragmentos específicos sin leer el contenido completo
- Esta funcionalidad es especialmente útil para combinaciones productivas de fragmentos de diferentes documentos
- El sistema permite leer varias secciones de varios documentos simultáneamente, lo que ahorra tokens y tiempo de procesamiento

## Metodología de Búsqueda en la Documentación

Para resolver problemas o encontrar información específica en la documentación de Cognee:

1. **Buscar en el índice**: Primero identifica qué archivos del índice contienen información relevante usando las funciones de búsqueda
2. **Leer secciones específicas**: Extrae las secciones relevantes usando los números de línea y direcciones de sección
3. **Verificar ejemplos prácticos**: Consulta archivos de ejemplo como `examples/getting-started-with-cognee.md` para ver casos de uso reales
4. **Analizar patrones de código**: Busca patrones específicos de importación y uso en los archivos de documentación

Por ejemplo, para resolver problemas de importación como `from cognee import Cognee`, puedes:
- Buscar en los archivos de ejemplo cómo se realiza la importación correctamente
- Encontrarás que la forma correcta es simplemente `import cognee` y luego usar `cognee.funcion()` directamente
