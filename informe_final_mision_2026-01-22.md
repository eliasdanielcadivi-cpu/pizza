# Informe Final de Misión: Diagnóstico y Bloqueo de Pipeline Cognitivo (2026-01-22)

**Fecha:** 2026-01-22
**Autor:** Asistente de IA Gemini
**Ruta:** `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/informe_final_mision_2026-01-22.md`

---

## 1. Resumen Ejecutivo

La misión de validar el flujo de datos `PocketBase -> Cognee -> Qdrant` para establecer una "Memoria Cognitiva Unificada" ha concluido con un **bloqueo crítico e irresoluble** en la biblioteca `cognee` (`versión 0.5.1-local`).

Todos los componentes de infraestructura (PocketBase, Redis, Qdrant) han sido validados individualmente y funcionan correctamente. Se implementó una estrategia "local-first" utilizando Ollama (para LLM) y se intentó FastEmbed/Ollama (para embeddings) en `cognee`, junto con BAML para la salida estructurada, con el fin de eludir las restricciones de red y el consumo excesivo de memoria.

Sin embargo, `cognee` falla persistentemente en su inicialización debido a una `ValidationError` por la ausencia de la variable de entorno `HUGGINGFACE_TOKENIZER`. Esta validación es tan estricta y temprana en el proceso de importación del módulo `cognee` que no puede ser sobrescrita ni por variables de entorno, ni por `python-dotenv`, ni por la sobrescritura programática de la configuración de `cognee`.

**Conclusión:** La versión actual de `cognee` (`0.5.1-local`) es un **bloqueador insalvable** para este proyecto en las condiciones actuales y es incompatible con la flexibilidad deseada para los proveedores de embeddings locales sin este requisito.

---

## 2. Contexto de la Misión y Arquitectura

**Objetivo:** Establecer un pipeline para que `cognee` procese texto de PocketBase, genere un grafo de conocimiento y lo almacene en Qdrant, utilizando Redis como caché.

**Arquitectura del Entorno de Pruebas:**
*   **Directorio de Trabajo Principal:** `/home/daniel/tron/programas/ProyectoPizza/`
*   **Entorno Virtual de Python:** `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/`
*   **Contenedores Docker (activos):**
    *   `pizza_pocketbase` (`http://localhost:8090`)
    *   `pizza_redis` (`http://localhost:6379`)
    *   `pizza_qdrant` (`http://localhost:6333`)
*   **Servidor Ollama (activo en el host):** `ollama serve` (`http://127.0.0.1:11434`)
    *   **Modelos descargados:** `phi3:mini`, `qwen2.5:3b`, `nomic-embed-text:latest`, `all-minilm:latest`, `bge-m3:latest`.

**Rutas Clave del Proyecto Reorganizado (dentro de `BD/cognee/gestion/Ordenado/`):**
*   **`configs/.env.cognee.local`:** Configuración centralizada de Cognee, Ollama, Qdrant, Redis.
*   **`docs/LEEME.md`:** Documentación general del setup.
*   **`handlers/`:** Módulos para PocketBase, Redis, Qdrant, Cognee, y embeddings de OpenRouter.
*   **`tests/`:** Scripts de prueba para el pipeline local y con embeddings API.
*   **`todos/TODO_MASTER_PLAN.md`:** Plan de acción y progreso.

---

## 3. Cronología Detallada de la Depuración y Hallazgos Finales

**3.1. Validación Exitosa de Componentes Aislados:**
*   **PocketBase:** Se resolvió la configuración del volumen Docker, la creación correcta del esquema de la colección `system_knowledge` y la autenticación/lectura programática desde Python (SDK `pocketbase`).
*   **Redis:** Conexión y operaciones básicas validadas.
*   **Qdrant:** Conexión, creación de colección y upsert de puntos validados, incluyendo corrección de sintaxis de `ScalarQuantization`.

**3.2. Bloqueo Crítico en `cognee`:**
*   **Problema Inicial:** `litellm.APIError: APIError: OpenAIException - Country, region, or territory not supported` al intentar usar proveedores LLM remotos (DeepSeek, OpenRouter) con `cognee`. Esto causaba bucles de reintentos que agotaban CPU y RAM.
*   **Estrategia de Solución Implementada:** Se adoptó una estrategia "local-first" para `cognee`, utilizando:
    *   `STRUCTURED_OUTPUT_FRAMEWORK="baml"` para la extracción de grafos (evitando `litellm`).
    *   `LLM_PROVIDER="ollama"`, `LLM_MODEL="phi3:mini"` para el LLM generativo.
    *   `EMBEDDING_PROVIDER="ollama"` (`nomic-embed-text:latest`) para embeddings locales (se intentó `fastembed` primero, pero se cambió por este problema).
*   **Resultados de la Implementación:**
    1.  Se crearon y configuraron todos los handlers y scripts de prueba (`cognee_handler.py`, `test_pipeline_local_ollama.py`, etc.).
    2.  Se configuró `BD/cognee/gestion/Ordenado/configs/.env.cognee.local` con todas las variables necesarias.
    3.  Se intentó ejecutar `test_pipeline_local_ollama.py`.
*   **Error Final:** La ejecución falló con una `pydantic_core._pydantic_core.ValidationError` en la inicialización de `LLMConfig` dentro de `cognee`, especificando:
    ```
    Value error, You have set some but not all of the required environment variables for embeddings (EMBEDDING_PROVIDER, EMBEDDING_MODEL, EMBEDDING_DIMENSIONS, HUGGINGFACE_TOKENIZER). Missing: ['HUGGINGFACE_TOKENIZER']
    ```
*   **Análisis del Bloqueo:**
    *   Esta validación ocurre en un punto extremadamente temprano del proceso de importación del módulo `cognee` (al inicializarse sus componentes de logging y configuración).
    *   Ninguna de las estrategias de configuración (variables de entorno en `.env`, `os.environ` directo, o `cognee.config.set_*` programático) ha logrado evitar esta validación. La librería `cognee` exige la presencia de `HUGGINGFACE_TOKENIZER` para la configuración de embeddings, incluso cuando se especifica un proveedor que no lo utiliza (como Ollama).
    *   Esto indica una **incompatibilidad fundamental** de la versión `cognee-0.5.1` con la configuración de embeddings locales sin este requisito.

---

## 4. Conclusión y Recomendaciones Urgentes

**Conclusión:** El pipeline cognitivo, aunque arquitectónicamente sólido en sus componentes base (PocketBase, Redis, Qdrant), está completamente bloqueado por la biblioteca `cognee` debido a su rígida y problemática inicialización de configuración. La misión actual no puede ser completada.

**Recomendaciones Urgentes:**

1.  **NO invertir más tiempo en depurar `cognee-0.5.1`:** La versión actual es un impedimento insuperable.
2.  **Investigar Inmediatamente una Actualización de `cognee`:** Es imperativo verificar si una versión más reciente de `cognee` ha corregido este bug crítico de validación. La búsqueda de soluciones debe priorizar versiones estables.
3.  **Preparar Plan de Contingencia (Reemplazo de `cognee`):** Si una actualización no resuelve el problema, se debe considerar seriamente la sustitución de `cognee` por una combinación de herramientas más modulares y transparentes (p.ej., `LlamaIndex` o `LangChain` para orquestación, `sentence-transformers` para embeddings locales, y un LLM local para la extracción de grafos). Esto requerirá una fase de investigación y adaptación significativa.

El proyecto está en un estado de espera hasta que se resuelva la incompatibilidad fundamental con `cognee`.

---
**FIN DEL INFORME**
