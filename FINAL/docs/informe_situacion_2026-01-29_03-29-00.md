# Informe de Situación: Persistencia del Error de Tokenizador en Ingesta de Cognee

**Fecha:** 2026-01-29_03-29-00
**Autor:** Asistente de IA Gemini
**Ruta:** `/home/daniel/tron/programas/ProyectoPizza/FINAL/docs/informe_situacion_2026-01-29_03-29-00.md`

---

## 1. Resumen Ejecutivo

La ingesta de documentos en Cognee (`query_cognee.py --ingest data/maestro.md`) sigue fallando con un error persistente relacionado con el tokenizador (`tiktoken`), a pesar de extensivos esfuerzos de depuración, modificaciones de código y la eliminación de cachés. El problema se manifiesta como un intento de Cognee de mapear un modelo de embedding (`bge-small-en-v1.5`) a un tokenizador de `tiktoken`, lo cual es incorrecto para este tipo de modelo.

Se han implementado y documentado modificaciones en los archivos internos de la librería `cognee` (`get_embedding_engine.py`, `FastembedEmbeddingEngine.py`) para corregir el hardcoding del tokenizador y asegurar el paso de la configuración correcta. Sin embargo, el error se mantiene idéntico, sugiriendo un mecanismo de inicialización o un fallback no identificado que anula los cambios realizados.

---

## 2. Error Actual Persistente

**Mensaje de Error Exacto:**
```
Error durante el procesamiento del documento con Cognee real: 'Could not automatically map bge-small-en-v1.5 to a tokeniser. Please use `tiktoken.get_encoding` to explicitly get the tokeniser you expect.'
```
Este error ocurre cuando se intenta la ingesta de `data/maestro.md` utilizando `query_cognee.py` con el entorno de Ollama y el modelo `bge-small-en-v1.5`.

---

## 3. Cronología de Depuración y Acciones Realizadas

### 3.1. Problemas Iniciales y Ajustes del Entorno

*   **`AttributeError: module 'cognee' has no attribute 'setup'`:** Se descubrió que `cognee` se configura vía variables de entorno, no con un método `setup()`. `query_cognee.py` fue refactorizado para operar sobre el módulo `cognee` global y configurar el entorno mediante `os.environ`.
*   **Encapsulación de Ollama:** Se identificó y corrigió una violación de la Directiva #2 (Contención Total de Dependencias) al usar un `ollama` global. El binario de Ollama ahora se instala en `FINAL/bin/` mediante un script `instalar-ollama.py` proporcionado por el usuario, y se inicia con `iniciar_ollama.sh`. `FINAL/LEEME.md` y mi memoria fueron actualizados con este proceso.
*   **`SyntaxError: unterminated string literal`:** Corregido un error de sintaxis en `query_cognee.py`.
*   **Errores de Ruta:** Se corrigieron múltiples errores de ruta (`'FINAL/venv/bin/python': No existe el archivo o el directorio`) al ejecutar `query_cognee.py` desde la raíz del proyecto, ajustando la llamada a `./venv/bin/python scripts/query_cognee.py`.

### 3.2. Diagnóstico del Error de `tiktoken` y Modificaciones de la Librería Cognee

*   **Aparición del Error `tiktoken`:** Tras resolver los problemas iniciales, el sistema comenzó a fallar con el error `tiktoken` mencionado.
*   **Investigación de `LLMConfig`:** Se descubrió que `cognee/infrastructure/llm/config.py` (`LLMConfig`):
    *   Gestiona configuraciones de LLM y embeddings, a pesar de su nombre.
    *   Contiene una validación para la variable de entorno `HUGGINGFACE_TOKENIZER`.
*   **Intento de Solución con `HUGGINGFACE_TOKENIZER`:** Se añadió `os.environ["HUGGINGFACE_TOKENIZER"] = "BAAI/bge-small-en-v1.5"` en `query_cognee.py`.
*   **Hallazgo de Hardcoding de `TikTokenTokenizer`:** Se identificó que `cognee/infrastructure/databases/vector/embeddings/FastembedEmbeddingEngine.py` *hardcodeaba* la instanciación de `TikTokenTokenizer` en su método `get_tokenizer()`, lo cual es incompatible con modelos `fastembed` como BGE.
*   **Modificaciones Directas a la Librería Cognee (y Reversión):**
    *   **Primer intento:** Se modificó `FastembedEmbeddingEngine.py` para usar `HuggingFaceTokenizer` en su lugar. El error persistió.
    *   **Intervención del usuario y nueva metodología:** A petición del usuario, se revirtieron todos los cambios en `FastembedEmbeddingEngine.py`, se crearon backups de los archivos originales y se estableció una bitácora de cambios (`FINAL/docs/gestion/bitacora_cambios_cognee.md`) para documentar futuras modificaciones. Se priorizó la búsqueda de soluciones no invasivas.
*   **Descubrimiento del problema de `embedding_provider`:** Mediante depuración (`print` en `get_embedding_engine.py`), se reveló que la función `create_embedding_engine` recibía `embedding_provider = "openai"` en lugar de `"fastembed"`. Esto se debía a un mismatch en el nombre de la variable de entorno: `EmbeddingConfig` esperaba `EMBEDDING_PROVIDER` mientras que el script enviaba `EMBEDDING_MODEL_PROVIDER`.
*   **Corrección de `EMBEDDING_PROVIDER`:** Se modificó `query_cognee.py` para establecer `os.environ["EMBEDDING_PROVIDER"] = "fastembed"`.
*   **Aplicación de Cambios Invasivos Documentados:** Con la nueva metodología, se aplicaron formalmente los cambios necesarios a la librería Cognee:
    1.  **`get_embedding_engine.py`:** Modificado para pasar el parámetro `huggingface_tokenizer` al constructor de `FastembedEmbeddingEngine`.
    2.  **`FastembedEmbeddingEngine.py`:** Modificado para aceptar `huggingface_tokenizer` en su `__init__`, almacenar este valor y usarlo para instanciar `HuggingFaceTokenizer` en `get_tokenizer()`.
*   **Eliminación de `__pycache__`:** Se eliminaron los directorios `__pycache__` para forzar la recarga de todos los módulos.

---

## 4. Análisis de la Impasse Actual

A pesar de todos los pasos lógicos y las modificaciones directas (y ahora documentadas y respaldadas) al código fuente de Cognee, el error `tiktoken` **persiste sin cambios**.

*   Las variables de entorno (`EMBEDDING_PROVIDER="fastembed"`, `EMBEDDING_MODEL="BAAI/bge-small-en-v1.5"`, `HUGGINGFACE_TOKENIZER="BAAI/bge-small-en-v1.5"`) se confirman como correctamente establecidas y recibidas por el script `query_cognee.py`.
*   La lógica en `get_embedding_engine.py` ahora pasa `huggingface_tokenizer` a `FastembedEmbeddingEngine`.
*   `FastembedEmbeddingEngine.py` ha sido modificado para usar `HuggingFaceTokenizer` con el modelo correcto.
*   Los cachés de Python (`__pycache__`) han sido borrados.

**Esto lleva a la conclusión de que hay una capa de abstracción o un mecanismo de carga/fallback adicional en Cognee que aún no hemos identificado y que está causando que `tiktoken.encoding_for_model()` se invoque con un modelo no compatible (bge-small-en-v1.5).** El mensaje de error idéntico sugiere que la llamada a `tiktoken` ocurre de forma consistente, a pesar de nuestros esfuerzos para redirigir el flujo hacia `HuggingFaceTokenizer`.

---

## 5. Hipótesis sobre la Persistencia del Error

1.  **Fallback Global o Configuración Heredada:** Podría existir una configuración global o una clase base que, por defecto, intenta obtener un tokenizador `tiktoken` en ciertos escenarios, incluso después de que `FastembedEmbeddingEngine` se haya inicializado correctamente con `HuggingFaceTokenizer`.
2.  **Múltiples Puntos de Instanciación de Tokenizadores:** Aunque modificamos `FastembedEmbeddingEngine.py`, podría haber otro componente de Cognee que necesite un tokenizador para el *mismo* modelo de embedding y lo esté obteniendo a través de una ruta de código diferente, quizás una que no respeta la configuración de `EMBEDDING_PROVIDER` o `HUGGINGFACE_TOKENIZER`.
3.  **Problema en `TextEmbedding` de `fastembed` o `litellm`:** El error `tiktoken` podría estar originándose dentro de la implementación de `fastembed.TextEmbedding` o `litellm` (que Cognee usa internamente) cuando se le pasa el modelo `bge-small-en-v1.5`, y no directamente en el código de Cognee que elige el adaptador del tokenizador. Sin embargo, el mensaje de error es muy específico de `tiktoken.get_encoding`.
4.  **Incompatibilidad Fundamental con la Versión de Cognee:** El informe anterior (`informe_final_mision_2026-01-22.md`) ya sugería problemas de rigidez en la configuración de Cognee 0.5.1. Es posible que el diseño de esta versión no permita una configuración tan granular o que contenga lógica de fallback muy agresiva.

---

## 6. Próximos Pasos Propuestos (para discusión con el usuario)

Para avanzar y resolver este bloqueo, propongo los siguientes pasos de depuración:

1.  **Eliminar la línea `self.tokenizer = self.get_tokenizer()` en `FastembedEmbeddingEngine.py`:** Si el error desaparece o cambia, confirmaría que `get_tokenizer` es de hecho el punto de falla. Si el error persiste, indica que la llamada a `tiktoken` se produce *antes* o *fuera* de la instanciación del tokenizador por defecto del `FastembedEmbeddingEngine`. **(Esta es una medida de diagnóstico invasiva y temporal, solo para entender el flujo).**
2.  **Realizar una búsqueda global del método `tiktoken.encoding_for_model`:** Identificar cada lugar donde se invoca esta función, ya que es la que produce el mensaje de error exacto. Esto puede revelar un punto de llamada inesperado.
3.  **Buscar si existe una configuración global para "desactivar" `tiktoken` o forzar un tipo de tokenizador a nivel más alto.** Examinar el código de inicialización de Cognee o las clases base de configuración.
4.  **Consultar la documentación oficial de Cognee (online si es necesario):** Buscar "custom tokenizer", "embedding configuration without OpenAI", "fastembed tokenizer setup". Esto podría revelar una variable de entorno o un parámetro de configuración que aún no hemos descubierto.

Es crucial abordar esto con cautela y documentar cada paso en la bitácora.

---
**FIN DEL INFORME**
