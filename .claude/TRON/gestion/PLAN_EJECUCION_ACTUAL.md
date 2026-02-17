# Plan de Ejecución: TRON V2 "Bare Metal"
**Fecha de Creación:** 2026-01-04 13:28:07

**Objetivo:** Implementar la arquitectura TRON V2 "Bare Metal" según las directrices especificadas, asegurando una estructura modular, nativa y eficiente en el uso de tokens.

---

## Etapa 1: Preparación del Entorno y Estructura Fundamental

*   [x] **Subtarea 1.1:** Crear los directorios base para la nueva arquitectura.
    *   `mkdir -p .claude/rules`
    *   `mkdir -p TRON/CORE/utilidades`

*   **Punto de Control:** Al finalizar esta etapa, informaré al usuario de la creación de la estructura de carpetas y solicitaré confirmación para proceder con la Etapa 2.

---

## Etapa 2: Implementación de Módulos y Herramientas CORE

*   [x] **Subtarea 2.1:** Aislar la lógica de verificación de peso en su propio módulo.
    *   Crear el archivo `TRON/CORE/utilidades/verificador_peso.py`.
    *   *Nota: El contenido será extraído de la versión anterior de `gestion_git.py`.*

*   [x] **Subtarea 2.2:** Actualizar la herramienta de gestión de Git.
    *   Modificar `TRON/CORE/herramientas/gestion_git.py` para:
        *   Usar `git revert` como método de retroceso por defecto (`modo="seguro"`).
        *   Importar y usar `verificador_peso.py` en lugar de tener la lógica duplicada.

*   [x] **Subtarea 2.3:** Crear la nueva herramienta de búsqueda ligera.
    *   Crear el archivo `TRON/CORE/herramientas/buscador_google_labs.py`.

*   [x] **Subtarea 2.4:** Actualizar el despachador para integrar la nueva herramienta.
    *   Modificar `TRON/CORE/despachador.py` para que reconozca y ejecute el comando `explorar_avanzado` a través de `buscador_google_labs.py`.

*   **Punto de Control:** Al finalizar esta etapa, informaré al usuario sobre la creación y actualización de los módulos CORE y solicitaré confirmación para proceder con la Etapa 3.

---

## Etapa 3: Configuración de Reglas y Protocolos de la IA

*   [ ] **Subtarea 3.1:** Crear el archivo de protocolos para la IA.
    *   Crear `.claude/rules/protocolos_tron.md` con el mapeo de intenciones a comandos del despachador.

*   [ ] **Subtarea 3.2:** Crear la guía de viaje en el tiempo para la IA.
    *   Crear `.claude/rules/guia_git_viajero.md`.
    *   **RECORDATORIO:** Debo solicitar al usuario el contenido exacto y literal para este archivo.

*   [ ] **Subtarea 3.3:** Crear el archivo de configuración de permisos y hooks.
    *   Crear `.claude/settings.json` para gestionar los permisos de las herramientas.

*   **Punto de Control:** Al finalizar esta etapa, informaré al usuario que la configuración de la IA está completa y solicitaré confirmación para la limpieza final.

---

## Etapa 4: Limpieza y Verificación Final

*   [ ] **Subtarea 4.1:** Eliminar artefactos obsoletos.
    *   Borrar el archivo `TRON_PROTOCOLS.md` original, ya que ha sido migrado a `.claude/rules/protocolos_tron.md`.

*   [ ] **Subtarea 4.2:** Verificación final.
    *   Realizar un listado del árbol de directorios para confirmar que la estructura final coincide con la planificada.

*   **FIN DE LA MISIÓN:** Una vez completado, informaré al usuario que la implementación de TRON V2 ha finalizado con éxito. La lista de tareas no será borrada.
