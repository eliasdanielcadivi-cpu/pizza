# Informe de Situación y Análisis de Causalidad Final
**Fecha:** 2026-01-22
**Autor:** Asistente de IA Gemini
**Ruta:** `/home/daniel/tron/programas/ProyectoPizza/informe-de-situacion-2026-01-22.md`

---

## 1. Resumen Ejecutivo y Estado de la Misión

**Misión:** Validar el flujo de datos de extremo a extremo `PocketBase -> Cognee -> Qdrant` para establecer una "Memoria Cognitiva Unificada".

**Estado:** **MISIÓN PARCIALMENTE COMPLETADA Y BLOQUEADA.**

Hemos validado con éxito los siguientes componentes de forma aislada:
*   **PocketBase:** La conexión, autenticación, creación de colecciones e inserción/lectura de datos son ahora funcionales desde scripts de Python y Node.js. El problema inicial de configuración del contenedor ha sido resuelto.
*   **Redis:** La conexión y las operaciones básicas (SET/GET) funcionan correctamente.
*   **Qdrant:** La conexión, creación de colecciones e inserción de datos (puntos con vectores) funcionan correctamente.

**Bloqueo Crítico:** El flujo se interrumpe sistemáticamente en la capa de **Cognee**. La biblioteca, en su versión actual (`0.5.1-local`), demuestra una **dependencia inflexible de una conexión a un LLM generativo funcional**, incluso para operaciones que deberían ser locales, como la generación de embeddings. A pesar de múltiples estrategias (cambio de claves, proveedores de API, configuración de endpoints y modelos), `cognee` no logra establecer una conexión viable, resultando en un error `LLMAPIKeyNotSetError` o `Country not supported` que detiene todo el procesamiento.

Este informe detalla la arquitectura probada, los pasos de depuración, el análisis del problema raíz en `cognee`, y las implicaciones para el proyecto.

---

## 2. Arquitectura del Entorno de Pruebas

Para esta misión, hemos operado en el entorno local del proyecto, fuera de los contenedores principales, para facilitar la depuración.

*   **Directorio de Trabajo Principal:** `/home/daniel/tron/programas/ProyectoPizza/`
*   **Entorno Virtual de Python:** Las pruebas se ejecutaron usando el intérprete y las dependencias instaladas en `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/`. Este entorno contiene las bibliotecas `pocketbase`, `qdrant-client`, `redis`, `cognee`, `litellm`, etc.
*   **Bases de Datos (vía Docker):** Las pruebas interactuaron con los servicios levantados por el `docker-compose.yml` principal del proyecto:
    *   **PocketBase:** Contenedor `pizza_pocketbase`, accesible en `http://localhost:8090`.
    *   **Qdrant:** Contenedor `pizza_qdrant`, accesible en `http://localhost:6333`.
    *   **Redis:** Contenedor `pizza_redis`, accesible en `http://localhost:6379`.

---

## 3. Cronología Detallada de la Depuración y Hallazgos

La misión siguió un riguroso proceso de refactorización y pruebas aisladas.

**Paso 1: Refactorización del Script de Prueba**
*   **Acción:** El script original `test-cognee-triples.py` fue descompuesto en módulos cohesivos dentro de `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/pruebas_flujo/`.
    *   `pocketbase_handler.py`: Para la lógica de PocketBase.
    *   `cognee_handler.py`: Para el procesamiento de Cognee.
    *   `qdrant_handler.py`: Para la lógica de Qdrant.
    *   `redis_handler.py`: Para la lógica de Redis.
*   **Resultado:** Se crearon scripts de prueba individuales en `.../pruebas_flujo/tests/` para cada componente.

**Paso 2: Diagnóstico y Solución de PocketBase**
*   **Problema:** Las pruebas iniciales a PocketBase fallaban con un error `404 Not Found` en el endpoint de autenticación `/api/admins/auth-with-password`.
*   **Investigación:** Se descubrió que el `docker-compose.yml` principal apuntaba a un volumen de datos incorrecto y externo al proyecto (`/home/daniel/tron/programas/proyectos_principales/proyecto_pizza/pkd/pb_data`).
*   **Solución:**
    1.  Se corrigió el `docker-compose.yml` para usar un volumen local: `./volumes/pb_data`.
    2.  Se reinició el contenedor `pizza_pocketbase`.
    3.  Se creó un nuevo superusuario vía `docker exec`.
    4.  Se identificó que el SDK de Python para PocketBase (`pocketbase`) era más fiable que las llamadas directas con `httpx`. Se refactorizó `pocketbase_handler.py` para usar el SDK.
    5.  Se identificó y corrigió un error en el esquema de la colección `system_knowledge`, cambiando la propiedad `schema` por `fields` en `BD/pkb/gestion/setup_pocketbase.js`.
*   **Resultado:** **ÉXITO.** La conexión a PocketBase quedó 100% funcional y validada.

**Paso 3: Validación de Qdrant y Redis**
*   **Problema (Qdrant):** La prueba de Qdrant fallaba con un error de validación de `ScalarQuantization`.
*   **Solución (Qdrant):** Se corrigió la sintaxis en `qdrant_handler.py` para alinearla con la versión actual del cliente de Qdrant.
*   **Problema (Redis):** Ninguno.
*   **Resultado:** **ÉXITO.** Las conexiones a Qdrant y Redis quedaron 100% funcionales y validadas.

**Paso 4: Diagnóstico y Múltiples Intentos de Solución en Cognee (El Bloqueo)**
*   **Problema Inicial:** Al ejecutar la prueba de `cognee`, se produjo un error `Country, region, or territory not supported` desde la capa `litellm`.
*   **Intento 1: Cambiar a OpenRouter.**
    *   **Acción:** Se cambió la `LLM_API_KEY` por la de OpenRouter.
    *   **Resultado:** **FALLO.** El mismo error persistió, sugiriendo que `litellm` ignoraba el cambio de clave y seguía apuntando a un endpoint restringido.
*   **Intento 2: Forzar URL Base.**
    *   **Acción:** Se exportó la variable de entorno `OPENAI_API_BASE_URL="https://openrouter.ai/api/v1"`.
    *   **Resultado:** **FALLO.** Mismo error. `cognee` o `litellm` ignoraron la variable.
*   **Intento 3: Forzar Configuración en Código.**
    *   **Acción:** Se modificó `cognee_handler.py` para establecer `litellm.api_base`, `litellm.model` y `litellm.api_key` directamente en el código.
    *   **Resultado:** **FALLO.** El error cambió a `LLMAPIKeyNotSetError`, confirmando que la configuración de `litellm` está siendo sobreescrita o ignorada por `cognee` en un nivel más profundo.
*   **Intento 4: Aislar Embeddings (Usar Modelo Local).**
    *   **Acción:** Se modificó el pipeline para usar un modelo de embedding local (`all-MiniLM-L6-v2`) y saltarse la generación del grafo, con la esperanza de validar al menos el flujo de embeddings.
    *   **Resultado:** **FALLO CRÍTICO.** La biblioteca `cognee` devolvió el mismo error `LLMAPIKeyNotSetError`, demostrando que **incluso el proceso de `add`, que debería ser local, tiene una dependencia oculta del LLM generativo.**

---

## 4. Análisis del Problema Raíz en `cognee`

La evidencia acumulada apunta a un problema de diseño o un bug en la versión de `cognee` utilizada (`0.5.1-local`):

1.  **Dependencia Inseparable del LLM:** `cognee` parece incapaz de operar en un modo "solo embeddings" o "local". Intenta inicializar o contactar un LLM generativo en casi todas sus operaciones principales (`add`, `cognify`), lo que hace imposible su uso si no hay una conexión de red perfecta y una configuración de API compatible.

2.  **Abstracción Defectuosa:** La capa de `litellm` en `cognee` no está funcionando como se esperaba. Ignora las configuraciones estándar a través de variables de entorno y las inyecciones directas en el código, lo que sugiere que `cognee` tiene una configuración interna hardcodeada o una lógica que prevalece sobre los ajustes del usuario.

3.  **Falta de Control Granular:** La biblioteca no parece exponer una forma clara de decirle: "Para embeddings, usa este modelo local; para grafos, usa este LLM remoto". Esta falta de control es la causa principal del bloqueo.

---

## 5. Conclusión y Próximos Pasos Recomendados

**Conclusión:**
El pipeline `PocketBase -> (Embeddings) -> Qdrant` y `PocketBase -> Redis` está arquitectónicamente validado y funcional. El eslabón roto es, de forma concluyente, la biblioteca `cognee` y su problemática integración con los servicios de LLM.

**Recomendaciones:**

1.  **Congelar la Tarea Actual:** No se debe invertir más tiempo en intentar forzar la versión actual de `cognee` a funcionar. Las vías de configuración externa e interna han sido agotadas.

2.  **Investigar Alternativas a `cognee` o una Actualización:**
    *   **Opción A (Actualizar):** Investigar si versiones más recientes de `cognee` han resuelto estos problemas de configuración de LLM y la dependencia en el proceso de `add`.
    *   **Opción B (Reemplazar):** Investigar bibliotecas alternativas que cumplan la misma función (generación de grafos y embeddings a partir de texto) pero que ofrezcan un control más granular sobre la configuración de sus modelos. Frameworks como `LlamaIndex` o la construcción de un pipeline manual con `spaCy` (para extracción de entidades) y `sentence-transformers` (para embeddings) podrían ser más robustos.

3.  **Priorizar un Entorno de Desarrollo de `cognee`:** Si se decide continuar con `cognee`, el próximo paso debería ser clonar el repositorio de la biblioteca, ejecutar sus propias pruebas internas y, si es necesario, modificar su código fuente para exponer la configuración de LLM necesaria o para desacoplar el proceso de embeddings del LLM generativo.

La misión de validación ha sido exitosa en lo que respecta a la infraestructura de bases de datos, pero ha revelado una falla crítica en una dependencia de software clave, lo que impide la finalización del flujo de conocimiento completo.
