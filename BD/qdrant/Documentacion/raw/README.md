# Documentación de Qdrant

Este directorio contiene la documentación completa de Qdrant, incluyendo guías, tutoriales y ejemplos para integrar y utilizar Qdrant como base de datos vectorial.

## Contenido de la Documentación

La documentación está organizada en diferentes categorías temáticas:

- **Conceptos básicos**: Introducción a Qdrant, búsqueda vectorial, colecciones, puntos, carga útil, etc.
- **Tutoriales**: Desde principiantes hasta avanzados, cubriendo casos de uso específicos
- **Guías técnicas**: Administración, optimización, seguridad, monitorización, etc.
- **Integraciones**: Con frameworks, plataformas y herramientas externas
- **Ejemplos prácticos**: Casos de uso reales y recetas de implementación
- **API y Snippets**: Ejemplos de código en varios lenguajes de programación

## Índices Disponibles

### Índice Legible para Humanos
El archivo `indice_documentacion.md` contiene una representación estructurada de toda la documentación disponible, mostrando rutas de carpetas y nombres de documentos en un formato fácil de leer.

### Índice para Inteligencia Artificial
El script `generar_indice_documentacion.py` puede regenerar un índice optimizado para procesamiento automático, útil para sistemas de recuperación de información y RAG (Retrieval-Augmented Generation).

## Directorios Relevantes

Los siguientes directorios contienen información especialmente importante para el proyecto:

- [cognee.md](file:///home/daniel/tron/programas/ProyectoPizza/BD/qdrant/Documentacion/raw/qdrant-landingtrab/content/documentation/frameworks/cognee.md) - Documentación sobre la integración con Cognee, un framework para aplicaciones de IA
- [/advanced-tutorials](file:///home/daniel/tron/programas/ProyectoPizza/BD/qdrant/Documentacion/raw/qdrant-landingtrab/content/documentation/advanced-tutorials) - Tutoriales avanzados para casos de uso complejos
- [/embeddings](file:///home/daniel/tron/programas/ProyectoPizza/BD/qdrant/Documentacion/raw/qdrant-landingtrab/content/documentation/embeddings) - Información sobre diferentes modelos de embeddings y su integración
- [/examples](file:///home/daniel/tron/programas/ProyectoPizza/BD/qdrant/Documentacion/raw/qdrant-landingtrab/content/documentation/examples) - Ejemplos prácticos de implementación
- [/fastembed](file:///home/daniel/tron/programas/ProyectoPizza/BD/qdrant/Documentacion/raw/qdrant-landingtrab/content/documentation/fastembed) - Documentación sobre FastEmbed, la biblioteca de embeddings rápidos
- [/guides](file:///home/daniel/tron/programas/ProyectoPizza/BD/qdrant/Documentacion/raw/qdrant-landingtrab/content/documentation/guides) - Guías técnicas para administración y optimización
- [/headless/snippets](file:///home/daniel/tron/programas/ProyectoPizza/BD/qdrant/Documentacion/raw/qdrant-landingtrab/content/documentation/headless/snippets) - Fragmentos de código para operaciones comunes
- [/tutorials-and-examples](file:///home/daniel/tron/programas/ProyectoPizza/BD/qdrant/Documentacion/raw/qdrant-landingtrab/content/documentation/tutorials-and-examples) - Tutoriales y ejemplos combinados

## Estructura del Repositorio

```
qdrant-landingtrab/
├── content/
│   └── documentation/          # Documentación principal
│       ├── concepts/           # Conceptos fundamentales
│       ├── overview/           # Visión general
│       ├── guides/             # Guías técnicas
│       ├── tutorials/          # Tutoriales paso a paso
│       ├── examples/           # Ejemplos prácticos
│       ├── frameworks/         # Integraciones con frameworks
│       ├── embeddings/         # Modelos de embeddings
│       ├── advanced-tutorials/ # Tutoriales avanzados
│       ├── fastembed/          # Documentación de FastEmbed
│       ├── headless/           # Operaciones sin interfaz
│       └── ...
```

## Cómo Utilizar Esta Documentación

1. Explora los directorios relevantes según tus necesidades específicas
2. Consulta el índice legible para navegar rápidamente por la documentación
3. Usa el script de generación de índice para actualizar la estructura cuando se añada nueva documentación
4. Revisa los ejemplos prácticos para casos de uso reales