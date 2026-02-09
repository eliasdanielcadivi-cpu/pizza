# Documentación Integral del Pipeline Cognitivo - Bandeja de Salida (2026-01-22)

Este documento es un artefacto consolidado que resume el estado actual, la arquitectura, los problemas encontrados y el plan de acción propuesto para el pipeline cognitivo del "Proyecto Pizza". Su propósito es proporcionar toda la información necesaria, de manera granularmente descriptiva y explicativa, a un modelo externo para su análisis y asistencia en la resolución del bloqueo crítico.

---

## 1. Resumen Ejecutivo de la Situación Actual

La misión de establecer un pipeline `PocketBase -> Cognee -> Qdrant` para una "Memoria Cognitiva Unificada" se encuentra en un **estado de bloqueo crítico e insuperable** con la versión actual de la biblioteca `cognee` (`0.5.1-local`).

Hemos validado y configurado exitosamente todos los componentes de infraestructura (PocketBase, Redis, Qdrant) y sus respectivas conexiones. Se desarrolló una estrategia "local-first" para `cognee` (utilizando Ollama para el LLM generativo y Ollama/FastEmbed para embeddings locales) para mitigar problemas de red y recursos. Sin embargo, `cognee` falla en su inicialización con una `ValidationError` que exige la variable de entorno `HUGGINGFACE_TOKENIZER`, incluso cuando el proveedor de embeddings configurado no la requiere (Ollama). Esta validación ocurre de forma tan temprana e inflexible que no puede ser eludida.

**En síntesis: El proyecto está bloqueado por una incompatibilidad fundamental de la versión de `cognee` con la configuración deseada para embeddings locales.** Este informe consolida todos los hallazgos y el contexto necesario para una evaluación externa.

---

## 2. Arquitectura del Entorno de Pruebas y Componentes

El entorno se ha establecido para permitir pruebas y depuración local, con servicios de base de datos ejecutándose en contenedores Docker y Ollama en el host.

**2.1. Directorios y Entornos:**
*   **Directorio Base del Proyecto:** `/home/daniel/tron/programas/ProyectoPizza/`
*   **Entorno Virtual de Python (para scripts):** `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/`
    *   **Contiene:** `cognee`, `pocketbase` (SDK Python), `qdrant-client`, `redis`, `ollama` (SDK Python), `python-dotenv`, `baml_py`, `fastembed`.
*   **Directorio de Trabajo Reorganizado:** `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/gestion/Ordenado/`
    *   **Propósito:** Centralizar configuración, handlers y scripts de prueba.

**2.2. Contenedores Docker (Componentes del Pipeline Activos):**
Los servicios se gestionan mediante `docker-compose.yml` en la raíz del proyecto.
*   **PocketBase (Base de Datos Relacional / Fuente de Datos):**
    *   **Nombre del Contenedor:** `pizza_pocketbase`
    *   **Accesible en:** `http://localhost:8090`
    *   **Estado:** `UP` y funcional.
    *   **Función:** Almacena la "materia prima" (textos) en la colección `system_knowledge`.
*   **Qdrant (Base de Datos Vectorial / Memoria a Largo Plazo):**
    *   **Nombre del Contenedor:** `pizza_qdrant`
    *   **Accesible en:** `http://localhost:6333`
    *   **Estado:** `UP` y funcional.
    *   **Función:** Almacenará los vectores y grafos generados por `cognee`.
*   **Redis (Caché / Memoria a Corto Plazo):**
    *   **Nombre del Contenedor:** `pizza_redis`
    *   **Accesible en:** `http://localhost:6379`
    *   **Estado:** `UP` y funcional.
    *   **Función:** Gestión de contexto rápido.

**2.3. Ollama Server (LLM y Embeddings Locales):**
*   **Ejecución:** En el sistema host, gestionado por `systemctl` (`sudo systemctl start ollama`).
*   **Accesible en:** `http://127.0.0.1:11434`
*   **Estado:** `UP` y funcional.
*   **Modelos Descargados (`ollama list`):**
    *   `phi3:mini` (LLM para `cognify`)
    *   `qwen2.5:3b` (LLM alternativo)
    *   `nomic-embed-text:latest` (Embeddings locales, si se usa Ollama para embeddings)
    *   `bge-m3:latest` (Embeddings locales, alta calidad)
    *   `all-minilm:latest` (Embeddings locales)
    *   `llama3:latest`, `deepseek-coder:latest` (otros LLMs, menos prioritarios para esta misión)

**2.4. Flujo General del Pipeline (Objetivo):**
```
[PocketBase] --(raw_content)--> [Handlers Python] --(data)--> [Cognee (Ollama/BAML)] --(grafo/vectores)--> [Qdrant]
                                                                        ^
                                                                        |
                                                                  [Redis (Cache)]
```

---

## 3. Claves de API y Configuraciones Relevantes

*   **Clave de OpenRouter (obtenida de `TRON/bin/tron_config.yaml`):**
    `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`
*   **Clave de DeepSeek (obtenida de `TRON/bin/tron_config.yaml`):**
    `sk-40911d890144453aa2bb03f1d3adb578`
*   **Credenciales de PocketBase (para `admin@pizzaproject.local`):**
    `SuperSecurePassword123!`

---

## 4. Análisis del Bloqueo Crítico (`cognee` - Versión `0.5.1-local`)

**4.1. Problema Raíz:**
La biblioteca `cognee` falla en su inicialización con una `ValidationError` (`Value error, Missing: ['HUGGINGFACE_TOKENIZER']`) al intentar cargar su `LLMConfig`. Esta validación es extremadamente temprana (ocurre durante la importación del módulo `cognee` o sus submódulos) y es inflexible.

**4.2. Intentos Fallidos de Solución:**
*   **Variables de Entorno:**
    *   `EMBEDDING_PROVIDER="fastembed"` / `EMBEDDING_MODEL="sentence-transformers/all-MiniLM-L6-v2"` (FastEmbed maneja sus propios tokenizers).
    *   `EMBEDDING_PROVIDER="ollama"` / `EMBEDDING_MODEL="nomic-embed-text:latest"` (Ollama gestiona sus propios embeddings).
    *   `HUGGINGFACE_TOKENIZER=""` (añadido a `.env.cognee.local` y probado en el shell).
*   **Sobrescritura Programática:** Se utilizaron las funciones `cognee.config.set_*` para forzar la configuración de LLM, Embeddings, VectorDB y Cache en tiempo de ejecución, *después* de `load_dotenv`.
*   **Resultado:** Todos los intentos fallaron. La `ValidationError` persiste, bloqueando la ejecución del pipeline local.

**4.3. Consecuencia:**
La versión actual de `cognee` (`0.5.1-local`) es incompatible con la configuración de embeddings locales (FastEmbed u Ollama) sin una variable `HUGGINGFACE_TOKENIZER` que no es pertinente para estos proveedores. Esto impide la ejecución de cualquier operación de `cognee`, incluso la adición de datos y la generación de embeddings, que no deberían depender de HuggingFace.

---

## 5. Prioridad de Modelos para Futuras Pruebas/Configuraciones

En caso de que se pueda solucionar el problema de `cognee`, la prioridad de modelos es la siguiente:

**5.1. Modelos de Embeddings (Prioridad):**
1.  **`bge-m3:latest`** (Ollama): Máxima calidad y multilingüe.
2.  **`nomic-embed-text:latest`** (Ollama): Balance ideal y mayor contexto.
3.  **`sentence-transformers/all-MiniLM-L6-v2`** (FastEmbed): Ultra rápido, fallback infalible.
4.  **OpenRouter API (modelos de bajo costo):** (`baai/bge-m3`, `thenlper/gte-large`, `intfloat/e5-large-v2`, `intfloat/multilingual-e5-large`, `openai/text-embedding-3-small`, `qwen/qwen3-embedding-8b`). (Precio <= `0.00000002` por prompt).

**5.2. LLMs para Extracción de Grafos (Prioridad - Vía Ollama):**
1.  **`phi3:mini`:** (Modelo por defecto en `.env.cognee.local`).
2.  **`qwen2.5:3b`:** Multilingüe, respaldo fuerte.
3.  **`deepseek-coder:latest`:** Solo para tareas de codificación.
4.  **`llama3:latest`:** Uso cauteloso, alto consumo de RAM.

---

## 6. Documentos Clave Copiados a `bandejadesalida` (con Rutas Relativas)

Esta carpeta `bandejadesalida/` contiene un snapshot de la configuración del proyecto y los resultados de la depuración hasta la fecha.

### 6.1. Handlers y Scripts de Prueba:

*   `cognee_handler.py` (Lógica de `cognee` con intentos de configuración)
*   `openrouter_embeddings_handler.py` (Manejo de embeddings vía API de OpenRouter)
*   `pocketbase_handler.py` (Interacción con PocketBase)
*   `qdrant_handler.py` (Interacción con Qdrant)
*   `redis_handler.py` (Interacción con Redis)
*   `test_pipeline_api_embeddings.py` (Script para probar embeddings API)
*   `test_pipeline_local_ollama.py` (Script para probar pipeline local - fallido)

### 6.2. Archivos de Configuración:

*   `.env.cognee.local` (Variables de entorno para la configuración)
*   `tron_config.yaml` (Claves de API del proyecto)
*   `docker-compose.yml` (Configuración de servicios Docker principales)

### 6.3. Documentación y Reportes de Estado:

*   `LEEME.md` (Este documento, resumen del estado actual)
*   `LEEME.md` (de `BD/cognee/gestion/Ordenado/docs/`)
*   `TODO_MASTER_PLAN.md` (Plan de acción detallado)
*   `pruebas_flujo_legacy/` (Carpeta con scripts de prueba anteriores)
*   `Leeme.md` (de `BD/pkb/`)
*   `pocketbase-api-documentation.md` (Documentación API de PocketBase)
*   `pocketbase-authentication-methods.md` (Documentación de autenticación de PocketBase)
*   `LEEME_TRON.md` (Documentación de la herramienta TRON)
*   `cognee.md` (Documentación conceptual de Cognee)
*   `paraQueContinuemosMañana.md` (Contexto de la última sesión)
*   `informe_final_mision_2026-01-22.md` (Informe final que documentó el bloqueo de `cognee`)
*   `master_setup_and_test_plan.md` (Plan de setup maestro)
*   `por-que-para-que-y-que.md` (Análisis inicial del problema)
*   `PosibleSolucionCognee.md` (Documento que propone la solución local con BAML/Ollama)

---
**FIN DEL DOCUMENTO INTEGRAL**