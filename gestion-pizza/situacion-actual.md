# Informe de Situación del Proyecto TRON v4.0 (Transferencia de Testigo)

**Fecha de Transmisión:** jueves, 8 de enero de 2026
**Agente Remitente:** Gemini CLI (Agente Anterior)

---

## 1. Contexto General del Proyecto TRON

TRON es un sistema operativo para proyectos, diseñado como una plantilla ligera, eficaz y económicamente inteligente, adaptable a diversos contextos. Su objetivo principal es ofrecer una capa de abstracción superior para gestionar la inyección segura y transparente de credenciales y variables de entorno, además de proporcionar una gestión inteligente de los modelos de lenguaje (LLM) y una contabilidad precisa de su uso y costo.

**Archivos clave para entender la visión general:**
*   `/home/daniel/tron/programas/ProyectoPizza/TRON/LEEME_TRON.md`: Manual operativo principal y descripción de la arquitectura general del proyecto.
*   `/home/daniel/tron/programas/ProyectoPizza/docker-compose.yml`: Define la infraestructura local, incluyendo PocketBase, Redis, Vector Factory y n8n, mostrando cómo TRON se integra en el ecosistema.

**Paradigmas y Filosofía:**
El proyecto se rige por principios como "Nativo Primero", "Eficiencia Máxima", "Inteligencia Externalizada" y "Seguridad por Defecto". Busca la resiliencia financiera y operativa, especialmente en el uso de modelos gratuitos con limitaciones.

---

## 2. Arquitectura Actual y Estado (TRON v4.0)

El objetivo de la versión 4.0 es la implementación de un sistema robusto con resiliencia financiera, contabilidad detallada de tokens y costos, y una gestión inteligente de modelos, priorizando el uso de alternativas gratuitas cuando sea posible.

**Componentes Principales:**

*   **`TRON/bin/tron` (Ejecutable principal):** Ha sido refactorizado a una clase `TronCLI` en Python. Es el orquestador que parsea argumentos, configura el entorno, se conecta a la base de datos y ejecuta el comando solicitado (ej. `claude`).
*   **`TRON/bin/tron_lib.py` (Librería de lógica de negocio):** Ha sido refactorizado a la clase `TronDBManager`. Encapsula toda la interacción con PocketBase, la gestión de modelos (sincronización, salud, selección inteligente) y las funciones de contabilidad.
*   **`TRON/bin/tron_config.yaml` (Configuración):** Almacena las credenciales de los proveedores (OpenRouter, DeepSeek, PocketBase) y define los perfiles de ejecución y variables de entorno globales.
*   **PocketBase:** Es la base de datos principal, ejecutándose en `http://localhost:8090`. Almacena la información de los modelos, el estado de salud y los registros de ejecución.

**Cambios Clave Implementados (Fase 1: Refactorización del Núcleo a un Modelo Orientado a Objetos - **COMPLETADA**):**

*   **Refactorización a un modelo Orientado a Objetos:**
    *   `tron_lib.py` fue refactorizado a la clase `TronDBManager`.
    *   `tron` fue refactorizado a la clase `TronCLI`.
*   **Gestión de Argumentos:** Integración de `argparse` en `TronCLI` para un manejo robusto de los argumentos de línea de comandos y generación automática de ayuda (`--help`).
*   **Depuración:** Configuración de un sistema de `logging` en `TronCLI` con soporte para `--debug`, que escribe logs detallados en `TRON/resultados/debug_install.log` (sobreescribible).
*   **Autenticación de PocketBase:** Se cambió la estrategia de autenticación de PocketBase en `TronDBManager` de `auth_via_api_key` a `auth_with_password`, usando las credenciales proporcionadas por el usuario.
*   **Corrección de Importaciones:** Se resolvieron problemas persistentes con la importación de `pocketbase-sdk`, corrigiendo `from pocketbase import Client` a `from pocketbase_sdk.client import Client`.
*   **Métodos Base en `TronDBManager`:** Se implementaron los siguientes métodos:
    *   `connect(user, password)`: Conecta y autentica con PocketBase.
    *   `init_db_collections()`: Asegura la existencia de las colecciones `openrouter_models`, `execution_logs` y `metadata`.
    *   `sync_market_data(openrouter_api_key)`: Sincroniza información de modelos de OpenRouter.
    *   `get_model_info(model_id)`: Recupera información de un modelo.
    *   `log_model_failure(model_id)`: Registra fallos de modelos (usando timestamp numérico).
    *   `get_openrouter_balance(openrouter_api_key)`: Consulta el balance de OpenRouter.
    *   `log_execution(model_id, tokens_in, tokens_out)`: Registra ejecuciones de modelos.
    *   `smart_model_selection(requested_model_id)`: Selecciona inteligentemente un modelo, buscando alternativas gratuitas y saludables.

**Trabajo Verificado (Fase 1 Completa):**

*   El archivo `tron_config.yaml` fue actualizado con las credenciales de usuario/contraseña de PocketBase.
*   La refactorización de `tron_lib.py` a la clase `TronDBManager` fue completada y verificada.
*   La refactorización de `tron` a la clase `TronCLI` fue completada (estructura base).
*   La conectividad a PocketBase con las nuevas credenciales y la inicialización de colecciones fue **verificada exitosamente** mediante un script de prueba (`test_connection.py`, ya eliminado).

---

## 3. Próximas Fases y Tareas Pendientes

El proyecto se encuentra en la transición a la **FASE 2: Implementación del "Cerebro Financiero"**.

**FASE 2: Implementación del "Cerebro Financiero" (En Curso, Tareas de Integración Restantes):**

*   **Objetivo:** Integrar las nuevas funcionalidades de `TronDBManager` (selección inteligente, balance, logging de ejecución) en el flujo de control del ejecutable principal `TronCLI`.
*   **Tareas Específicas para el Agente Receptor (Trasferencia):**
    1.  **Integrar `smart_model_selection` en `TronCLI`:** Antes de construir el entorno y ejecutar el comando, `TronCLI` debe llamar a `self.db_manager.smart_model_selection(final_model)` si el perfil es `openrouter` y el modelo es gratuito, para obtener el modelo final a utilizar.
    2.  **Integrar `get_openrouter_balance` en `TronCLI`:** Mostrar el balance de la cuenta de OpenRouter (`openrouter_live` key) y el costo estimado de la ejecución ANTES de lanzar el subproceso, proporcionando visibilidad al usuario.
    3.  **Integrar `log_execution` en `TronCLI`:**
        *   Modificar la ejecución del subproceso: Ya se cambió de `os.execvpe` a `subprocess.run` para permitir a `TronCLI` esperar la finalización del comando y realizar acciones post-ejecución.
        *   **Desafío:** La principal dificultad aquí es cómo obtener los `tokens_in` y `tokens_out` del comando ejecutado (`claude`). El comando `claude` CLI no devuelve los tokens directamente.
            *   **Solución propuesta:** Para la contabilidad precisa, será necesario que el `claude` CLI (o cualquier otro subproceso que genere tokens) tenga una forma de reportar estos valores (ej. escribiéndolos en `stdout` en un formato específico que `TronCLI` pueda parsear, o en un archivo temporal). **Se recomienda investigar cómo el `claude` CLI puede reportar los tokens utilizados.** Si no es posible, la contabilidad de tokens será una estimación basada en el prompt de entrada y la respuesta, o se requerirá un cambio en el `claude` CLI.
        *   Una vez que se puedan obtener los tokens, `TronCLI` debe llamar a `self.db_manager.log_execution(final_model, tokens_in, tokens_out)` después de la ejecución del subproceso.
    4.  **Lógica del Menú Interactivo (`--router`):**
        *   Actualmente es un placeholder. Se debe implementar la lógica para que, cuando se use `--router`, `TronCLI` muestre las opciones de modelos obtenidas de `TronDBManager` y permita al usuario seleccionar una.

**FASE 3: Modo por Lotes (Batch) y Puesta en Producción:**

*   **Objetivo:** Añadir funcionalidades avanzadas para automatización y robustez, y preparar el sistema para uso generalizado.
*   **Tareas Específicas:**
    1.  **Implementación del Modo Batch:** Añadir un nuevo argumento (ej. `--batch`) que active un bucle de ejecución persistente con reintentos (ej. espera exponencial) para comandos largos. En este modo, `smart_model_selection` y `log_model_failure` se usarán activamente para sortear fallos.
    2.  **Limpieza y Documentación:**
        *   Actualizar exhaustivamente `LEEME_TRON.md` con la arquitectura v4.0, todos los comandos, perfiles, funcionalidades y ejemplos de uso.
        *   Asegurar que todos los nuevos métodos y clases tengan `docstrings` y comentarios claros.
    3.  **Pruebas de Humo Final (End-to-End):**
        *   Ejecutar `tron openrouter <modelo-gratuito> claude -p "prueba"` para verificar la selección inteligente y el registro de costos.
        *   Simular fallos de modelos para probar el mecanismo de selección inteligente.
        *   Verificar el balance de OpenRouter y el `execution_log` en PocketBase.

---

## 4. Puntos Críticos, Inconvenientes y Paradigmas

**Inconvenientes Resueltos:**

*   **`ImportError` persistente con `pocketbase-sdk`:** Se diagnosticó y resolvió el `ModuleNotFoundError` causado por una importación incorrecta (`from pocketbase import Client` en lugar de `from pocketbase_sdk.client import Client`). Se realizó la corrección necesaria, confirmando el nombre del paquete y el módulo importable.
*   **Problemas de Entorno:** Se verificó que el uso del intérprete de Python del entorno virtual (`/home/daniel/.venv/bin/python3`) es crucial y se considerará para la modificación del shebang del script `tron` en el futuro.

**Decisión Arquitectónica Clave:**

*   **Cambio de `os.execvpe` a `subprocess.run` en `TronCLI`:** Esta es una desviación significativa del diseño original de "reemplazo de proceso" del bootstrap `tron`. Se tomó esta decisión para permitir que el proceso `TronCLI` padre **espere** la finalización del subproceso (`claude` u otro) y así pueda realizar tareas post-ejecución como la contabilidad de tokens y el registro de la ejecución en PocketBase.
    *   **Impacto:** Aunque añade una pequeña sobrecarga al mantener el proceso padre de Python en memoria, es esencial para las funcionalidades de contabilidad y gestión inteligente de modelos.

**Consideraciones para el Futuro (Paradigmas):**

El enfoque actual de la v4.0 es fuertemente **orientado a objetos**, encapsulando la lógica en `TronDBManager` y `TronCLI`. Este paradigma ofrece modularidad, reutilización y facilidad de mantenimiento.

*   **Sugerencia para el Agente Receptor:** Evaluar si, para ciertas partes del sistema, un enfoque **híbrido** o más "avanzado" (como patrones de diseño basados en composición, inyección de dependencias, o un diseño más funcional para la lógica de selección de modelos y orquestación) podría ser más eficaz y eficiente.
    *   Especialmente en el manejo de la lógica de "selección inteligente", donde la composición de estrategias de selección (ej. "priorizar gratis", "priorizar salud", "priorizar latencia") podría beneficiarse de un diseño más flexible y pluggable.
    *   Este agente reconoce el valor de la modularidad y limpieza que brinda el OOP, pero no descarta que la combinación de paradigmas pueda optimizar aún más el rendimiento o la adaptabilidad a requisitos futuros.

---

## 5. Archivos Relevantes y Su Ubicación

*   **Visión General del Proyecto:** `/home/daniel/tron/programas/ProyectoPizza/TRON/LEEME_TRON.md`
*   **Infraestructura Docker:** `/home/daniel/tron/programas/ProyectoPizza/docker-compose.yml`
*   **Ejecutable Principal (Clase `TronCLI`):** `/home/daniel/tron/programas/ProyectoPizza/TRON/bin/tron`
*   **Librería de la DB (Clase `TronDBManager`):** `/home/daniel/tron/programas/ProyectoPizza/TRON/bin/tron_lib.py`
*   **Configuración de Perfiles y Credenciales:** `/home/daniel/tron/programas/ProyectoPizza/TRON/bin/tron_config.yaml`
*   **Historial de Tareas y Estado (Anterior):** `/home/daniel/tron/programas/ProyectoPizza/TRON/bin/PENDIENTE.md`
*   **Log de Depuración:** `/home/daniel/tron/programas/ProyectoPizza/TRON/resultados/debug_install.log`

---

## 6. Credenciales y Acceso (Almacenadas en `tron_config.yaml`)

*   **PocketBase:**
    *   Usuario: `elprofesorverdad@gmail.com`
    *   Contraseña: `Copa007copa.`
*   **OpenRouter:** Clave de API (`openrouter_live`)
*   **DeepSeek:** Clave de API (`deepseek_live`)

---

Este informe proporciona una visión completa del estado actual del proyecto TRON. El siguiente agente debe retomar la **FASE 2** e integrar las funcionalidades de `TronDBManager` en la lógica de `TronCLI`, prestando especial atención a la obtención de tokens de los subprocesos para la contabilidad.
