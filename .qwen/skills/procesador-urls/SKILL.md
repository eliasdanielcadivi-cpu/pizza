---
name: procesador-urls
description: Procesa URLs específicas para extraer contenido web relevante. Usa cuando tengas URLs directas de documentación, artículos, o páginas web que necesites analizar.
allowed-tools: Bash(python3 TRON/CORE/despachador.py procesar_urls *), Read(TRON/resultados/web/explorador_web_resultados.json)
---

# Procesador URLs TRON

Sistema de destilación de contenido web para análisis eficiente de páginas específicas.

## Comando principal

```
python3 TRON/CORE/despachador.py procesar_urls '["url1", "url2", ...]'
```

Procesa URLs específicas para extraer contenido textual relevante, eliminando elementos superfluos (publicidad, navegación, scripts).

## Diferencias con explorador-web

| Característica | Explorador-web | Procesador-urls |
|----------------|----------------|-----------------|
| Entrada | Consulta de búsqueda | URLs directas |
| Proceso | Búsqueda en Google | Extracción de contenido |
| Resultado | Resultados de búsqueda | Contenido destilado |
| Caso de uso | Investigar temas | Analizar páginas específicas |

## Casos de uso ideales

- **Documentación técnica**: `https://docs.python.org/3/tutorial/`
- **Artículos tutoriales**: `https://example.com/tutorial-advanced-python`
- **Páginas de referencia**: `https://developer.mozilla.org/es/docs/Web/JavaScript`
- **Comparativa de contenido**: Múltiples URLs sobre mismo tema

## Características de extracción

1. **Destilación inteligente**: Usa la librería 'trafilatura' para extraer contenido principal
2. **Formato estructurado**: Salida JSON con título, texto, autor, fecha, y metadatos
3. **Ahorro de tokens**: Elimina ~80% del contenido irrelevante de páginas web
4. **Manejo de errores**: Continúa con siguientes URLs si una falla

## Ejemplos

### Procesar una URL
```
python3 TRON/CORE/despachador.py procesar_urls '["https://docs.python.org/3/tutorial/"]'
```

### Procesar múltiples URLs
```
python3 TRON/CORE/despachador.py procesar_urls '["https://example.com/doc1", "https://example.com/doc2"]'
```

## Formato de resultados

```json
{
  "url": "https://ejemplo.com",
  "title": "Título de la página",
  "text": "Contenido textual extraído...",
  "author": "Autor si disponible",
  "date": "Fecha si disponible",
  "word_count": 1500,
  "processed_at": "timestamp"
}
```

## Notas

- Las URLs deben estar entre comillas dentro del array JSON
- Ideal para análisis posterior con otras herramientas TRON
- Los resultados se acumulan en `TRON/resultados/web/explorador_web_resultados.json`