# TODO: Plan Maestro de Configuración y Pruebas del Pipeline Cognitivo (2026-01-22)

Este TODO detalla los pasos de implementación para establecer el pipeline cognitivo con `cognee` en modo local (Ollama + BAML + FastEmbed) y para la configuración de pruebas de embeddings vía API.

---

## Fase 1: Preparación del Entorno (Completada en Interacción Anterior)

1.  **[completed] Instalar Dependencias de Python:** Instalar `"cognee[baml,fastembed]"`, `ollama` y `python-dotenv` en el entorno virtual `BD/cognee/venv/`.
    *   `Comando:` `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/bin/pip install "cognee[baml,fastembed]" ollama python-dotenv`
2.  **[completed] Verificar Instalación de Ollama:** Comprobar que el comando `ollama` esté disponible en el sistema.
    *   `Comando:` `command -v ollama`
    *   `Servidor:` `sudo systemctl start ollama` (asegurarse de que `ollama serve` esté ejecutándose como servicio)
3.  **[completed] Descargar Modelos LLM Locales:** Descargar los modelos necesarios con Ollama.
    *   `Comandos:`
        *   `ollama pull phi3:mini`
        *   `ollama pull qwen2.5:3b`
        *   `ollama pull nomic-embed-text:latest`
    *   `Propósito:` LLMs para `cognify` y embeddings locales (si se prefiere sobre FastEmbed).

## Fase 2: Configuración del Proyecto (Centralizada y Ordenada)

1.  **[completed] Organización de la Estructura:** Mover `gestion-pizza/pruebas_flujo/*` a `BD/cognee/gestion/Ordenado/pruebas_flujo_legacy/`. Crear `handlers`, `tests`, `configs`, `docs`, `todos` en `BD/cognee/gestion/Ordenado/`.
2.  **[completed] Crear `.env.cognee.local`:** Crear el archivo `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/configs/.env.cognee.local` y poblarlo con las variables de entorno para BAML, Ollama, FastEmbed, Qdrant y Redis.
    *   `Ruta del Archivo:` `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/configs/.env.cognee.local`
    *   `Contenido:` Ver `BD/cognee/gestion/Ordenado/docs/LEEME.md` (Sección 3.1).
3.  **[completed] Crear `BD/cognee/gestion/Ordenado/docs/LEEME.md`:** Documento principal del nuevo setup.
    *   `Ruta del Archivo:` `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/docs/LEEME.md`

## Fase 3: Refactorización e Implementación de Handlers (COMPLETADA)

1.  **[completed] `pocketbase_handler.py`:** Implementado en `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/handlers/` con la función `get_knowledge_records(collection_name: str) -> list[str]`.
2.  **[completed] `redis_handler.py`:** Copiado a `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/handlers/`.
3.  **[completed] `qdrant_handler.py`:** Implementado en `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/handlers/`. Compatible con la salida de `cognee_handler.py`.
4.  **[completed] `cognee_handler.py`:** Implementado en `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/handlers/` para usar BAML, Ollama y FastEmbed, cargando la configuración desde `.env.cognee.local`.
5.  **[completed] `openrouter_embeddings_handler.py`:** Implementado en `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/handlers/`.

## Fase 4: Creación de Scripts de Prueba (COMPLETADA)

1.  **[completed] `test_pipeline_local_ollama.py`:** Implementado en `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/tests/`. Orquesta el flujo `PocketBase -> Cognee (local) -> Qdrant`.
2.  **[completed] `test_pipeline_api_embeddings.py`:** Implementado en `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/tests/`. Orquesta el flujo `PocketBase -> Cognee (embeddings API) -> Qdrant`.

## Fase 5: Ejecución y Verificación

1.  **[pending] Ejecutar `test_pipeline_local_ollama.py`:** Monitorear RAM y CPU.
2.  **[pending] Ejecutar `test_pipeline_api_embeddings.py`:** Monitorear RAM y CPU (si aplica).

## Fase 6: Documentación y Cierre

1.  **[pending] Actualizar `BD/cognee/gestion/Ordenado/docs/LEEME.md`:** con hallazgos y detalles finales de la implementación.
2.  **[pending] Generar Informe Final de Misión:** Detallando la implementación exitosa de la solución local, los resultados de las pruebas y el estado final del pipeline.