# Tareas y Subtareas del Proyecto TRON v4.0

## Fase 1: Refactorización del Núcleo a un Modelo Orientado a Objetos (COMPLETADA)

*   Refactorización de `tron_lib.py` a la clase `TronDBManager`
*   Refactorización de `tron` a la clase `TronCLI`
*   Integración de `argparse` en `TronCLI`
*   Configuración de sistema de `logging` en `TronCLI`
*   Cambio de autenticación de PocketBase a `auth_with_password`
*   Corrección de importaciones de `pocketbase-sdk`
*   Implementación de métodos base en `TronDBManager`
*   Actualización de `tron_config.yaml` con credenciales de PocketBase
*   Verificación de conectividad a PocketBase e inicialización de colecciones

---

## Fase 2: Implementación del "Cerebro Financiero" (COMPLETADA)

### Tareas Principales

1. **Integrar `smart_model_selection` en `TronCLI`**
   *   Antes de construir el entorno y ejecutar el comando, `TronCLI` debe llamar a `self.db_manager.smart_model_selection(final_model)` si el perfil es `openrouter` y el modelo es gratuito
   *   Obtener el modelo final a utilizar

2. **Integrar `get_openrouter_balance` en `TronCLI`**
   *   Mostrar el balance de la cuenta de OpenRouter (`openrouter_live` key) antes de lanzar el subproceso
   *   Mostrar el costo estimado de la ejecución
   *   Proporcionar visibilidad al usuario

3. **Integrar `log_execution` en `TronCLI`**
   *   Modificar la ejecución del subproceso: Ya se cambió de `os.execvpe` a `subprocess.run`
   *   Investigar cómo el `claude` CLI puede reportar los tokens utilizados
   *   Soluciones posibles:
     *   Parsear `stdout` del comando `claude` en busca de información de tokens
     *   Generar archivo temporal con información de tokens
   *   Obtener `tokens_in` y `tokens_out` del comando ejecutado
   *   Llamar a `self.db_manager.log_execution(final_model, tokens_in, tokens_out)` después de la ejecución del subproceso

4. **Lógica del Menú Interactivo (`--router`)**
   *   Implementar la lógica para que, cuando se use `--router`, `TronCLI` muestre las opciones de modelos obtenidas de `TronDBManager`
   *   Permitir al usuario seleccionar una opción

---

## Fase 3: Modo por Lotes (Batch) y Puesta en Producción (COMPLETADA)

### Tareas Principales

1. **Implementación del Modo Batch**
   *   Añadir un nuevo argumento (ej. `--batch`) que active un bucle de ejecución persistente
   *   Implementar reintentos con espera exponencial para comandos largos
   *   Usar activamente `smart_model_selection` y `log_model_failure` para sortear fallos

2. **Limpieza y Documentación**
   *   Actualizar exhaustivamente `LEEME_TRON.md` con la arquitectura v4.0
   *   Incluir todos los comandos, perfiles, funcionalidades y ejemplos de uso
   *   Asegurar que todos los nuevos métodos y clases tengan `docstrings` y comentarios claros

3. **Pruebas de Humo Final (End-to-End)**
   *   Ejecutar `tron openrouter <modelo-gratuito> claude -p "prueba"` para verificar la selección inteligente y el registro de costos
   *   Simular fallos de modelos para probar el mecanismo de selección inteligente
   *   Verificar el balance de OpenRouter y el `execution_log` en PocketBase
   *   Crear script de pruebas de humo (`pruebas_humo.sh`)

---

## Fase 4: Pruebas y Validación Final (COMPLETADA)

### Tareas Principales

1. **Pruebas sin cabeza de funcionalidades programáticas**
   *   Verificar importación de clases principales
   *   Validar carga de configuración
   *   Probar conexión a base de datos
   *   Verificar selección inteligente de modelos
   *   Comprobar consulta de balance de OpenRouter
   *   Validar análisis de argumentos
   *   Probar construcción de entorno

2. **Creación de informes y documentación**
   *   Crear informe detallado de uso (`informe_uso_v4.0.md`)
   *   Documentar pruebas interactivas para el usuario (`pruebas_interactivas_usuario.md`)

3. **Preparación de pruebas interactivas**
   *   Identificar pruebas que requieren interacción humana
   *   Documentar procedimientos de prueba detallados
   *   Especificar resultados esperados para cada prueba