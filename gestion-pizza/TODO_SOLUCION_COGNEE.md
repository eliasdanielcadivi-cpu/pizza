# TODO: Plan de Acción - Solución Local para Cognee

**Misión:** Implementar la solución 100% local para el pipeline de Cognee, eliminando las dependencias de red y resolviendo los errores de bloqueo geográfico y consumo de memoria.

## Fase 1: Preparación del Entorno Local

1.  **[pending] Instalar Dependencias de Python:** Instalar `"cognee[baml,fastembed]"` y `ollama` en el entorno virtual `BD/cognee/venv/`.
2.  **[pending] Verificar Instalación de Ollama:** Comprobar si el comando `ollama` está disponible en el sistema.
3.  **[pending] Descargar Modelos LLM Locales:** Ejecutar `ollama pull phi3:mini` y `ollama pull qwen2.5:3b` para tener los modelos necesarios disponibles localmente.

## Fase 2: Configuración Centralizada

1.  **[pending] Crear Archivo de Entorno:** Crear el archivo `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/.env.cognee.local` y poblarlo con las variables de entorno para BAML, Ollama, FastEmbed, Qdrant y Redis, como se especifica en la documentación.

## Fase 3: Refactorización Final de los Handlers

1.  **[pending] Actualizar `pocketbase_handler.py`:** Añadir una función `get_knowledge_records` que retorne una lista de todos los `raw_content` de la colección `system_knowledge`.
2.  **[pending] Re-escribir `cognee_handler.py`:** Implementar la nueva lógica que carga el archivo `.env`, configura Cognee para usar BAML y Ollama, y procesa los textos de forma completamente local.
3.  **[pending] Adaptar `qdrant_handler.py`:** Asegurar que la función de almacenamiento sea compatible con la estructura de datos que devuelve la nueva implementación de `cognee`.

## Fase 4: Prueba de Integración Final

1.  **[pending] Crear `test_local_pipeline.py`:** Crear el script de orquestación final en `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/pruebas_flujo/`.
2.  **[pending] Ejecutar Pipeline Completo:** Ejecutar `test_local_pipeline.py` desde el `venv` correcto para validar el flujo `PocketBase -> Cognee (local) -> Qdrant`.
3.  **[pending] Monitorear Recursos:** Durante la ejecución, observar el consumo de RAM con `free` o `htop` para validar el presupuesto estimado.

## Fase 5: Cierre de Misión

1.  **[pending] Documentar la Solución:** Crear un `README.md` en el directorio `pruebas_flujo/` que explique la nueva arquitectura, cómo configurarla y cómo ejecutar la prueba.
2.  **[pending] Generar Informe Final de Misión:** Escribir el informe de situación final, detallando la implementación exitosa de la solución local, los resultados de las pruebas y el estado final del pipeline.
