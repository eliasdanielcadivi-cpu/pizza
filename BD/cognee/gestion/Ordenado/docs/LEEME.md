# Documentación de Pruebas del Pipeline Cognitivo - Ordenado (2026-01-22)

Este directorio (`Ordenado`) centraliza la configuración, handlers y scripts de prueba para el pipeline cognitivo del Proyecto Pizza, siguiendo una estrategia "local-first" para resolver problemas de conectividad y rendimiento con `cognee`.

---

## 1. Propósito y Filosofía

El objetivo principal de esta reorganización es proporcionar un conjunto de herramientas y pruebas claras, mantenibles y altamente descriptivas para validar el flujo de datos `PocketBase -> Cognee -> Qdrant`. La filosofía detrás de esta implementación es:

*   **Visibilidad y No Ocultamiento:** Todos los archivos de configuración y scripts son explícitos, con nombres descriptivos de su función.
*   **Documentación Rigurosa:** Cada componente importante tiene su explicación y contexto.
*   **Modularidad:** División clara entre handlers, tests y configuraciones.
*   **"Local-First" para Robustez:** Priorizar soluciones que operen localmente para minimizar la dependencia de la red y evitar problemas geopolíticos (ej. Venezuela).
*   **Capacidad Híbrida:** Preparación para probar tanto modelos de embeddings locales como remotos vía API.

---

## 2. Arquitectura del Entorno y Rutas Clave

**Directorio Base del Proyecto:** `/home/daniel/tron/programas/ProyectoPizza/`
**Entorno Virtual de Python:** `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/`

### 2.1. Estructura del Directorio `Ordenado`

```
BD/cognee/gestion/Ordenado/
├── configs/
│   └── .env.cognee.local           # Variables de entorno para Cognee (Ollama, BAML, FastEmbed, Qdrant, Redis)
├── docs/
│   └── LEEME.md                    # Este documento, descripción general
├── handlers/
│   ├── cognee_handler.py           # Lógica de procesamiento con Cognee (Ollama/BAML/FastEmbed)
│   ├── pocketbase_handler.py       # Interacción con PocketBase
│   ├── qdrant_handler.py           # Interacción con Qdrant
│   ├── redis_handler.py            # Interacción con Redis
│   └── openrouter_embeddings_handler.py # (NUEVO) Gestión de embeddings vía API de OpenRouter
├── pruebas_flujo_legacy/           # Respaldo de scripts de prueba anteriores (gestion-pizza/pruebas_flujo/)
├── tests/
│   ├── test_local_pipeline.py      # Prueba de pipeline completo (local)
│   └── test_api_embeddings_pipeline.py # (NUEVO) Prueba de pipeline con embeddings vía API
└── todos/
    └── TODO_MASTER_PLAN.md         # Plan de acción detallado para el desarrollo y pruebas
```

### 2.2. Contenedores Docker Requeridos

Los siguientes servicios deben estar activos para ejecutar las pruebas. Se gestionan a través del `docker-compose.yml` principal del proyecto (en la raíz).

*   **PocketBase:** `pizza_pocketbase` (http://localhost:8090)
*   **Qdrant:** `pizza_qdrant` (http://localhost:6333)
*   **Redis:** `pizza_redis` (http://localhost:6379)
*   **Ollama (NO Docker por ahora):** El servidor de Ollama (`ollama serve`) debe ejecutarse directamente en el sistema host o como un servicio `systemd`.

---

## 3. Configuración y Uso

### 3.1. Archivo `.env.cognee.local` (Configs)

Este archivo en `BD/cognee/gestion/Ordenado/configs/.env.cognee.local` contiene todas las variables de entorno que configuran `cognee` y sus integraciones. Es cargado por los scripts Python utilizando `python-dotenv`.

**Claves de API de OpenRouter (del proyecto principal `TRON/bin/tron_config.yaml`):**

*   `openrouter_live: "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"` (para OpenRouter)
*   `deepseek_live: "sk-40911d890144453aa2bb03f1d3adb578"` (para DeepSeek)

**El archivo `.env.cognee.local` debe configurarse con estas claves para las pruebas API.**

### 3.2. Modelos de Ollama Descargados

Los siguientes modelos deberían estar disponibles localmente via Ollama (`ollama list`):

*   **LLMs para Extracción de Grafo:**
    *   `phi3:mini` (Prioridad 1, Microsoft, excelente para razonamiento en 8GB RAM)
    *   `qwen2.5:3b` (Prioridad 2, Alibaba, multilingüe)
*   **Modelos de Embeddings (si se usan con Ollama):**
    *   `nomic-embed-text:latest` (Prioridad 1, buen balance)
*   **Embeddings vía FastEmbed (NO requieren Ollama para servir):**
    *   `sentence-transformers/all-MiniLM-L6-v2` (Configurado por defecto en el `.env`, se descarga la primera vez que FastEmbed lo necesita).

---

## 4. Prioridad de Modelos (para Embeddings y LLMs)

**Modelos de Embeddings (Ollama y FastEmbed):**

1.  **`bge-m3:latest`** (Ollama): Máxima calidad y multilingüe. Se usará si se configura `EMBEDDING_PROVIDER="ollama"` y `EMBEDDING_MODEL="bge-m3:latest"`.
2.  **`nomic-embed-text:latest`** (Ollama): Balance ideal y mayor contexto.
3.  **`sentence-transformers/all-MiniLM-L6-v2`** (FastEmbed): Ultra rápido, fallback infalible. **Este es el recomendado por defecto en el `.env.cognee.local` para el modo local por su ligereza y eficiencia.**

**LLMs para Extracción de Grafos (Ollama):**

1.  **`qwen2.5:3b`:** Mejor LLM para chat en 8GB RAM, buena capacidad multilingüe.
2.  **`phi3:mini`:** LLM de respaldo eficiente, razonamiento sólido. **Este es el recomendado por defecto en el `.env.cognee.local`.**
3.  **`deepseek-coder:latest`:** Solo para tareas de programación específicas.
4.  **`llama3:latest`:** Muy pesado para 8GB, usar solo si los demás fallan y se tiene RAM extra.

---

## 5. Fases de Prueba y Ejecución

Se ejecutarán dos fases principales de pruebas para validar el pipeline:

### Fase A: Pipeline Cognitivo 100% Local (Ollama + BAML + FastEmbed)

*   **Propósito:** Confirmar la funcionalidad completa de `cognee` sin ninguna dependencia de red externa, resolviendo el bloqueo de `litellm` y minimizando el consumo de RAM.
*   **Archivos Clave:**
    *   `configs/.env.cognee.local` (con `EMBEDDING_PROVIDER="fastembed"` y `LLM_MODEL="phi3:mini"`)
    *   `handlers/pocketbase_handler.py`
    *   `handlers/cognee_handler.py` (usa BAML/Ollama/FastEmbed)
    *   `handlers/qdrant_handler.py`
    *   `tests/test_pipeline_local_ollama.py`
*   **Ejecución:**
    1.  Asegúrate de que los contenedores `pocketbase`, `qdrant`, `redis` estén corriendo (`docker compose up -d`).
    2.  Asegúrate de que `ollama serve` esté ejecutándose en el host (vía `systemctl start ollama` o en una terminal dedicada).
    3.  Asegúrate de que los modelos `phi3:mini` y `sentence-transformers/all-MiniLM-L6-v2` (para FastEmbed, se descarga automáticamente) estén disponibles.
    4.  Ejecuta desde la raíz del proyecto: `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/bin/python BD/cognee/gestion/Ordenado/tests/test_pipeline_local_ollama.py`
    5.  **Monitoreo:** Usa `free -h` o `htop` en paralelo para verificar el consumo de RAM.

### Fase B: Pruebas de Embeddings Vía API (OpenRouter)

*   **Propósito:** Validar la capacidad de usar modelos de embeddings remotos a través de una API externa (OpenRouter), según la lista de prioridad y presupuesto. Esto confirma el modo híbrido.
*   **Archivos Clave:**
    *   `configs/.env.cognee.local` (con `EMBEDDING_PROVIDER="custom"` y `EMBEDDING_ENDPOINT_REMOTE` configurado)
    *   `handlers/openrouter_embeddings_handler.py` (gestionará la llamada a la API de OpenRouter)
    *   `tests/test_pipeline_api_embeddings.py`
*   **Ejecución:**
    1.  **Modificar `.env.cognee.local`:** Cambiar la configuración de `EMBEDDING_PROVIDER` y las variables `EMBEDDING_MODEL` asociadas para apuntar a OpenRouter.
    2.  Ejecuta desde la raíz del proyecto: `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/bin/python BD/cognee/gestion/Ordenado/tests/test_pipeline_api_embeddings.py`

---

### 7.1. Resultados de la Ejecución de `test_pipeline_local_ollama.py` (2026-01-22 21:57:42)

*   **Resultado:** **FALLO CRÍTICO.**
*   **Detalles del Error:** El pipeline falló en la inicialización de `cognee` con una `ValidationError` relacionada con `LLMConfig`. El mensaje específico fue: `Value error, You have set some but not all of the required environment variables for embeddings (EMBEDDING_PROVIDER, EMBEDDING_MODEL, EMBEDDING_DIMENSIONS, HUGGINGFACE_TOKENIZER). Missing: ['HUGGINGFACE_TOKENIZER']`.
*   **Análisis:**
    *   Este error persiste a pesar de haber intentado:
        *   Establecer `HUGGINGFACE_TOKENIZER=""` en el archivo `.env.cognee.local`.
        *   Establecer `HUGGINGFACE_TOKENIZER=""` a nivel del shell antes de la ejecución.
        *   Sobrescribir la configuración de `cognee` programáticamente con `cognee.config.set_*` para usar Ollama como `EMBEDDING_PROVIDER` y `nomic-embed-text:latest` como `EMBEDDING_MODEL`.
    *   La validación se produce en el momento de la importación del módulo `cognee` (`cognee/__init__.py`), lo que hace imposible intervenir en la configuración lo suficientemente temprano.
    *   Esto indica que la versión actual de `cognee` (`0.5.1-local`) tiene una dependencia interna extremadamente rígida y un bug que exige `HUGGINGFACE_TOKENIZER` incluso cuando se usa FastEmbed u Ollama, y esta validación no puede ser bypassada.
*   **Conclusión:** La biblioteca `cognee` en su versión actual es un **bloqueador fundamental** para la implementación de embeddings locales con las configuraciones deseadas, impidiendo cualquier progreso en el pipeline cognitivo. No es posible ejecutar `cognee` en este entorno sin una actualización de la librería o una modificación de su código fuente.

## 8. Informe Final de Misión (Generación Pendiente)
