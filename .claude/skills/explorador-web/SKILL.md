---
name: explorador-web
description: Realiza búsquedas web avanzadas usando Google Labs. Usa cuando necesites investigar temas técnicos, encontrar documentación, o buscar soluciones a problemas. Alternativa a WebSearch/WebFetch.
allowed-tools: Bash(python3 TRON/CORE/despachador.py explorar_avanzado *), Read(TRON/resultados/web/explorador_web_resultados.json)
---

# Explorador Web TRON

Sistema de investigación web token-eficiente para búsquedas técnicas y documentación.

## Comando principal

```
python3 TRON/CORE/despachador.py explorar_avanzado "consulta de búsqueda"
```

Realiza búsquedas web usando Google Advanced Search con destilación inteligente de contenido para minimizar consumo de tokens.

## Características

1. **Token-eficiente**: Extrae solo contenido relevante, evita HTML/JS superfluo
2. **Resiliente**: Maneja límites de tasa (rate limiting) y errores de conexión
3. **Estructurado**: Resultados en JSON con título, snippet, URL y relevancia
4. **Persistente**: Resultados guardados en `TRON/resultados/web/explorador_web_resultados.json`

## Casos de uso

- Investigar tecnologías nuevas: "mejores prácticas React 2024"
- Buscar soluciones a errores: "error Python ImportError module not found"
- Encontrar documentación: "Django REST framework tutorial autenticación"
- Comparar herramientas: "vs code extensions Python development"

## Resultados

Los resultados se almacenan en formato JSON para análisis posterior:
```json
{
  "query": "consulta realizada",
  "timestamp": "fecha_hora",
  "results": [
    {
      "title": "Título página",
      "snippet": "Fragmento relevante",
      "url": "https://ejemplo.com",
      "relevance": 0.85
    }
  ]
}
```

## Notas técnicas

- Esta es la **única vía válida** para investigación web en TRON (WebSearch/WebFetch no funcionan)
- Para ver resultados anteriores: `Read(TRON/resultados/web/explorador_web_resultados.json)`
- Consultas específicas obtienen mejores resultados que generales
- Usa comillas para frases exactas: `explorar_avanzado "\"error específico\""`