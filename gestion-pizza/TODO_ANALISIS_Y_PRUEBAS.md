# TODO: Plan de Análisis y Pruebas del Flujo de Datos

**Misión:** Refactorizar y validar de forma aislada y luego integrada el flujo de datos PocketBase -> Cognee -> Qdrant, resolviendo los bloqueos de conexión y LLM.

## Fase 1: Preparación y Refactorización

1.  **[pending] Analizar el script `test-cognee-triples.py`:** Comprender a fondo su lógica actual para la refactorización.
2.  **[pending] Refactorizar `test-cognee-triples.py` en módulos:** Crear una estructura de directorio `pruebas_flujo/` en `gestion-pizza` y dividir la funcionalidad en los siguientes archivos:
    *   `pruebas_flujo/common/utils.py`: Para utilidades comunes (si aplica).
    *   `pruebas_flujo/pocketbase_handler.py`: Funciones para conectar, autenticar y leer de PocketBase.
    *   `pruebas_flujo/qdrant_handler.py`: Funciones para conectar, crear colección e insertar en Qdrant.
    *   `pruebas_flujo/redis_handler.py`: Funciones para conectar y probar operaciones básicas en Redis (basado en `docs/conee/cognee.md`).
    *   `pruebas_flujo/cognee_handler.py`: Funciones para envolver las llamadas a `cognee.add` y `cognee.cognify`.
3.  **[pending] Crear scripts de prueba individuales:** Crear scripts de prueba para cada componente en el directorio `pruebas_flujo/tests/`:
    *   `pruebas_flujo/tests/test_pocketbase_connection.py`: Para probar la conexión y lectura de PocketBase.
    *   `pruebas_flujo/tests/test_qdrant_connection.py`: Para probar la conexión y operaciones básicas de Qdrant.
    *   `pruebas_flujo/tests/test_redis_connection.py`: Para probar la conexión a Redis.
    *   `pruebas_flujo/tests/test_cognee_processing.py`: Para probar el procesamiento de Cognee con un texto estático, usando el wrapper `tron`.

## Fase 2: Pruebas de Conexión Aisladas

1.  **[pending] Probar Conexión a PocketBase:**
    *   Ejecutar `test_pocketbase_connection.py`.
    *   Primero, verificar si la colección `system_knowledge` existe y tiene datos.
    *   Si no tiene datos, investigar los scripts en `BD/pkb/gestion/` para poblarla. Si no hay un script adecuado, crear uno (`inject_system_knowledge.js`).
    *   Validar que la autenticación de admin funciona y se puede leer un registro.
    *   Notificar al usuario del resultado.
2.  **[pending] Probar Conexión a Qdrant:**
    *   Ejecutar `test_qdrant_connection.py`.
    *   Validar que el cliente puede conectar con el servidor Qdrant.
    *   Probar a crear una colección de prueba, insertar un vector de prueba y luego eliminarla.
    *   Notificar al usuario del resultado.
3.  **[pending] Probar Conexión a Redis:**
    *   Ejecutar `test_redis_connection.py`.
    *   Validar que el cliente puede conectar con el servidor Redis.
    *   Probar a establecer y obtener una clave de prueba.
    *   Notificar al usuario del resultado.
4.  **[pending] Probar Procesamiento de Cognee:**
    *   Ejecutar `test_cognee_processing.py` usando el wrapper `tron`: `tron deepseek python pruebas_flujo/tests/test_cognee_processing.py`.
    *   Validar que Cognee puede `cognify` un texto simple sin errores de LLM (gracias a `tron`).
    *   Validar que se genera una estructura de grafo como salida.
    *   Notificar al usuario del resultado.

## Fase 3: Prueba de Integración Final

1.  **[pending] Crear script de integración:** Crear `pruebas_flujo/run_full_pipeline.py` que utilice los *handlers* refactorizados para ejecutar el flujo completo.
2.  **[pending] Ejecutar el flujo completo:** Lanzar el script de integración, de nuevo usando el wrapper `tron`: `tron deepseek python pruebas_flujo/run_full_pipeline.py`.
3.  **[pending] Validar el resultado final:**
    *   Verificar que no hay errores durante la ejecución.
    *   Conectarse a Qdrant (usando el `qdrant_handler` o una herramienta externa) para verificar que los nodos del grafo se han insertado correctamente.
    *   Notificar al usuario del resultado final de la misión.

## Fase 4: Limpieza

1.  **[pending] Documentar los nuevos scripts:** Añadir un `README.md` en el directorio `pruebas_flujo/` explicando qué hace cada script y cómo ejecutarlo.
2.  **[pending] Eliminar scripts de prueba temporales (si aplica):** Limpiar cualquier archivo que no sea necesario para el producto final.
