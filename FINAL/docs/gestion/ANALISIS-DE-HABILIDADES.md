# Análisis de Habilidades y Metodología Evolutiva

**Versión:** 1.0
**Fecha:** 2026-01-29

*Este documento es un artefacto vivo que destila la metodología de trabajo y las habilidades desarrolladas durante la colaboración humano-IA en el laboratorio `FINAL`. Su propósito es doble: servir como **manual de operaciones para el agente de IA (Gemini)**, y funcionar como **registro auditable del proceso de descubrimiento y refinamiento metodológico**. El objetivo final es crear un ciclo de mejora continua, donde cada interacción exitosa refina las habilidades del agente, optimiza el consumo de recursos y acelera la consecución de los objetivos de experimentación.*

---

## 1. Análisis Retrospectivo: La Crónica de Depuración de `cognee`

El proceso para alcanzar el estado funcional actual, aunque no lineal, ha sido fundamental para destilar una metodología de trabajo robusta. A continuación se detalla el recorrido, aplicando el principio de **"humildad y desconfianza"**: cada paso se valida contra la documentación local antes de proceder.

### 1.1. Error: `LLMAPIKeyNotSetError`

*   **Síntoma:** `cognee` fallaba con `LLMAPIKeyNotSetError`, a pesar de que el objetivo era usar un modelo local (`Ollama`) que no debería requerir una clave de API de un proveedor externo como OpenAI.
*   **Proceso de Investigación y Descubrimiento:**
    1.  **Hipótesis Inicial (Incorrecta):** La primera suposición fue que establecer la variable de entorno `LLM_PROVIDER="ollama"` sería suficiente para que `cognee` ignorara la necesidad de una clave de API. Esto resultó ser falso.
    2.  **Consulta a Documentación Local (Punto de Inflexión):** Aplicando la metodología de "confiar en la documentación local primero", utilicé `search_file_content` en el directorio `docs/Documentación-definitiva-cognee/` con palabras clave como `ollama`, `response`, `schema`.
    3.  **Hallazgo Clave:** La búsqueda arrojó el documento `guides/setup-configuration/llm-providers.md`. Este archivo fue la piedra angular. Contenía una sección específica, "Ollama (Local)", que revelaba dos detalles cruciales y no intuitivos:
        *   La variable de entorno `LLM_API_KEY` **debe** tener el valor literal `"ollama"`. No debe estar vacía ni omitirse.
        *   La variable de entorno `LLM_ENDPOINT` debe ser especificada explícitamente, apuntando a la URL del servidor local de Ollama (ej. `http://localhost:11434/v1`).
*   **Acción Correctiva:** Se modificó el script `scripts/query_cognee.py` para inyectar estas dos variables de entorno en la función `configurar_entorno`.
*   **Habilidad Abstraída:** **Validación de Configuración Específica del Proveedor.** No se puede asumir que una configuración genérica (`LLM_PROVIDER`) anula todos los demás requisitos. Cada proveedor, incluso los locales, puede tener parámetros obligatorios y valores específicos que deben ser descubiertos en su documentación particular.

### 1.2. Error: `add() got an unexpected keyword argument 'datasetName'`

*   **Síntoma:** Tras resolver el error de la API, la ingesta de documentos fallaba en la llamada a la función `cognee.add()`.
*   **Proceso de Investigación y Descubrimiento:**
    1.  **Consulta a Documentación de Referencia (Pista Inicial):** La primera consulta fue al archivo `api-reference/add/add.md`, el cual indicaba que `datasetName` era un parámetro válido.
    2.  **Contraste con Ejemplos (Metodología Interdocumental):** Dado que la referencia teórica fallaba en la práctica, apliqué un análisis comparativo, una habilidad clave. Busqué ejemplos de uso de `add()` en otros documentos del directorio `docs/Documentación-definitiva-cognee/`.
    3.  **Hallazgo Clave:** El archivo `examples/getting-started-with-cognee.md` mostraba un patrón de uso diferente: `await cognee.add(file_path, node_set=["cognee_test_collection"])`.
    4.  **Conclusión:** Existía una clara discrepancia entre la documentación de la API de referencia y los ejemplos prácticos. El error en tiempo de ejecución validó que el ejemplo práctico reflejaba el comportamiento real de la versión de la librería instalada en el `venv`.
*   **Acción Correctiva:** Se modificó `scripts/query_cognee.py` para usar el parámetro `node_set` en lugar de `datasetName`.
*   **Habilidad Abstraída:** **Priorización de Ejemplos sobre Referencia Teórica.** Cuando la documentación de referencia de una API y los ejemplos de código funcionales entran en conflicto, se debe priorizar el patrón demostrado en los ejemplos. Los ejemplos son una forma de "prueba unitaria" de la documentación.

### 1.3. Resolución del Pydantic `ValidationError` (`Input should be a valid string`)

*   **Síntoma (Contexto Inicial):** En una ejecución anterior del script `query_cognee.py` (antes de la configuración proporcionada por `ejecutar_prueba.py`), el LLM (`tinyllama:1.1b`) devolvía una respuesta que el modelo Pydantic interno de `cognee` (llamado `Response`) no podía validar, ya que esperaba un `string` en el campo `content` pero recibía un `dict`. Esto indicaba un desajuste de esquema (`schema mismatch`).
*   **Proceso de Investigación y Resolución (a través del script `ejecutar_prueba.py` proporcionado):** La ejecución exitosa del script `/home/daniel/tron/programas/ProyectoPizza/FINAL-Original/scripts/ejecutar_prueba.py` ha demostrado que este `ValidationError` ha sido resuelto. El análisis de este script, junto con el archivo `config/config_prueba.yaml` que lo acompaña, revela que la resolución se logró mediante una configuración integral y correcta de las variables de entorno y los parámetros de `cognee`, que incluyen:
    *   **Configuración exhaustiva de variables de entorno:** El script `ejecutar_prueba.py` establece de forma explícita y correcta:
        *   `EMBEDDING_PROVIDER` (fastembed)
        *   `EMBEDDING_MODEL` (BAAI/bge-small-en-v1.5)
        *   `EMBEDDING_DIMENSIONS` (384)
        *   `HUGGINGFACE_TOKENIZER` (BAAI/bge-small-en-v1.5)
        *   `LLM_PROVIDER` (ollama)
        *   `LLM_MODEL` (llama3.1:8b)
        *   `LLM_ENDPOINT` (http://localhost:11434/v1)
        *   `LLM_API_KEY` (ollama)
        *   `GRAPH_DATABASE_PROVIDER` (kuzu)
        *   `VECTOR_DB_PROVIDER` (lancedb)
        *   `SYSTEM_ROOT_DIRECTORY` (ruta absoluta a `FINAL-Original/db`)
        *   `VECTOR_DB_URL` (ruta absoluta a `FINAL-Original/db/lancedb_data`)
        *   Se asegura que `OPENAI_API_KEY` no interfiera, asignándole un espacio.
    *   **Uso correcto de `node_set`:** El script utiliza `node_set=[node_set_name]` para la función `cognee.add()`, confirmando la resolución del error `datasetName` discutido anteriormente.
    *   **Manejo de rutas absolutas:** Las rutas a las bases de datos se construyen de forma absoluta, esencial para la estabilidad.
    *   **Limpieza de estado:** `await cognee.prune.prune_data()` y `await cognee.prune.prune_system(metadata=True)` aseguran un inicio limpio.
*   **Estado Actual:** El `Pydantic ValidationError` **ha sido resuelto** en el contexto del script `ejecutar_prueba.py` proporcionado, el cual realiza una ingesta real y exitosa de documentos en `cognee` utilizando la configuración de `config/config_prueba.yaml`.
*   **Lección Abstraída (Habilidad):** **Importancia de la Configuración Exhaustiva y Absoluta.** Los errores de validación de esquema, o cualquier error de inicialización de librerías complejas, a menudo se resuelven asegurando que todas las variables de entorno y parámetros de configuración de la librería estén establecidos de manera correcta, consistente y utilizando rutas absolutas y los nombres de parámetros exactos esperados por la implementación de la librería. La correcta inicialización del entorno es clave para evitar este tipo de errores, a menudo más complejos que una simple expectativa de tipo de datos.

---

## 2. Flujo de Trabajo Colaborativo Asimétrico: "Tú Ejecutas, Yo Analizo"

Nuestra interacción ha revelado un flujo de trabajo óptimo y seguro que debe ser formalizado como un principio operativo central.

*   **El Problema a Resolver:** Un agente de IA como yo opera en un entorno sandboxed. No tengo acceso real al sistema de archivos del usuario, a su `PATH`, o a las particularidades de su `venv`. Mi intento de ejecutar comandos (`run_shell_command`) llevó a errores de diagnóstico (como el `chdir(2) failed`), ya que mis suposiciones sobre el entorno del usuario eran fundamentalmente incorrectas. Esto es ineficiente y genera frustración.

*   **La Solución: Roles Asimétricos:**
    1.  **El Usuario es el "Sensor" y "Actuador":** El usuario es el único que interactúa directamente con el entorno real. Ejecuta los scripts, instala dependencias y realiza cualquier acción que modifique el estado del sistema. Su rol es ser el puente con la realidad del sistema operativo.
    2.  **La IA es el "Cerebro" Analítico:** Mi rol es permanecer en el dominio del análisis y la generación de código. Recibo los resultados (éxitos o errores) del usuario, los analizo, consulto la documentación, formulo una hipótesis y genero el *siguiente* artefacto (un script corregido, una nueva configuración, un plan de acción). No intento "hacer" nada directamente.

*   **El Ciclo Virtuoso:**
    1.  **Definición del Objetivo (Usuario):** "Quiero ingestar este documento".
    2.  **Análisis y Generación (IA):** Analizo el estado actual y genero `scripts/query_cognee.py`.
    3.  **Ejecución (Usuario):** El usuario ejecuta `./venv/bin/python scripts/query_cognee.py ...`.
    4.  **Reporte de Resultados (Usuario):** El usuario me provee la salida completa del comando.
    5.  **Análisis de Resultados y Refinamiento (IA):** Analizo el `stacktrace` del error, consulto la documentación, identifico la causa raíz (ej. `datasetName` incorrecto), y genero una nueva versión del script.
    6.  El ciclo se repite desde el paso 3.

*   **Beneficios Clave:**
    *   **Elimina Falsos Negativos:** Se evitan errores de diagnóstico basados en suposiciones incorrectas sobre el entorno del usuario.
    *   **Seguridad:** Se mantiene un límite claro. La IA no puede realizar acciones destructivas o no intencionadas en el sistema del usuario.
    *   **Eficiencia:** El foco se mantiene en el análisis del código y la lógica, no en la depuración de problemas de entorno.
    *   **Claridad de Roles:** Ambos participantes entienden perfectamente sus responsabilidades, lo que conduce a una colaboración más fluida y positiva.

---

## 3. Metodología Sintetizada para el "Perilleo" de Nuevos Modelos

El objetivo de este laboratorio es encontrar la combinación óptima de modelos de embedding y LLMs locales. Para lograrlo de forma segura y sistemática, sin alterar las configuraciones que ya funcionan, se establece la siguiente metodología de "Perilleo" (ajuste fino).

1.  **Aislar el Experimento:**
    *   **Acción:** Duplicar el archivo de configuración `config/config_prueba_actual.yaml` a un nuevo archivo con un nombre descriptivo, por ejemplo, `config_prueba_qwen_1.5.yaml`.
    *   **Propósito:** Crear un "sandbox" de configuración. Todos los experimentos con el nuevo modelo se realizarán en este archivo, dejando intacta la configuración funcional conocida.

2.  **Investigación Documental (Afilar el Hacha):**
    *   **Acción (Documentación del Modelo):** Localizar la documentación oficial del **nuevo modelo** a probar (ej. Qwen 1.5). Extraer todos sus parámetros de configuración relevantes: nombre exacto para `ollama pull`, dimensiones del embedding, prefijos de consulta recomendados, etc.
    *   **Acción (Documentación de la Infraestructura):** Consultar la documentación de **`cognee`** (ej. `llm-providers.md`, `embedding-providers.md`) para entender cómo se integra un nuevo modelo de ese tipo o proveedor. ¿Requiere alguna variable de entorno específica? ¿Hay algún parámetro de `LLMConfig` que deba ajustarse?

3.  **Poblar el Nuevo YAML de Prueba:**
    *   **Acción:** Rellenar el archivo `config_prueba_qwen_1.5.yaml` con las "perillas" identificadas en el paso anterior. Es una buena práctica incluir múltiples configuraciones comentadas para facilitar el cambio rápido entre ellas.
    *   **Ejemplo (`config_prueba_qwen_1.5.yaml`):**
        ```yaml
        prueba_activa:
          embedding_config:
            # Opción 1: Modelo base
            # embedding_model_name: "BAAI/bge-small-en-v1.5"
            # Opción 2: Nuevo modelo a probar
            embedding_model_name: "qwen:1.8b"
            # ... otros parámetros de embedding
          llm_config:
            # llm_model_name: "tinyllama:1.1b"
            llm_model_name: "qwen:1.8b"
          # ... etc
        ```

4.  **Adaptar el Script de Ejecución:**
    *   **Acción:** Modificar el script `scripts/query_cognee.py` para que, opcionalmente, pueda cargar un archivo de configuración diferente al por defecto.
    *   **Ejemplo (propuesta de modificación):** Añadir un argumento `--config` al script.
        ```python
        # En la sección de argparse
        parser.add_argument('--config', type=str, default='config/config_prueba_actual.yaml', help='Ruta al archivo de configuración de la prueba.')
        
        # Al cargar la configuración
        config = cargar_configuracion(args.config)
        ```

5.  **Ejecutar y Observar (Ciclo Colaborativo):**
    *   **Acción:** Iniciar el ciclo "Tú Ejecutas, Yo Analizo" usando el nuevo archivo de configuración.
        *   **Comando del Usuario:** `venv/bin/python scripts/query_cognee.py --ingest [archivo] --config config_prueba_qwen_1.5.yaml`
    *   **Propósito:** Documentar cada resultado, ajustar las "perillas" en el archivo YAML de prueba y repetir el ciclo hasta encontrar la configuración óptima para el nuevo modelo.

6.  **Integrar la Configuración Exitosa:**
    *   **Acción:** Una vez encontrada una configuración funcional y validada, esta puede ser integrada como una opción permanente en `config/models_config.yaml` o promovida para ser la nueva `config_prueba_actual.yaml`.
    *   **Propósito:** Consolidar el conocimiento adquirido y hacer que la nueva configuración esté disponible para futuras pruebas.

Este método controla la entropía de la experimentación, asegura la reproducibilidad y construye un conocimiento incremental y validado sobre las configuraciones del sistema.
