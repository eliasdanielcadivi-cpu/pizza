# Informe de Situación y Plan de Limpieza de Modelos

**Fecha:** 03 de Febrero de 2026
**Objetivo:** Analizar el uso de modelos, identificar redundancias y ejecutar un plan de cuarentena reversible para aislar componentes no esenciales, documentando el proceso para futuras acciones.

**ÚLTIMA ACTUALIZACIÓN:** Se han eliminado permanentemente TODOS los componentes que estaban en cuarentena. La limpieza de directorios y archivos está completa.

---

## 1. Verificación de Encapsulación del Proyecto `FINAL`

**Conclusión:** **Positiva, con una observación clave.**

El proyecto está excelentemente diseñado para ser autocontenido. Los scripts configuran las variables de entorno para que las dependencias (`db`, `models`) se almacenen localmente dentro de `FINAL/`.

-   **Observación sobre Ollama:** Los scripts intentan redirigir los modelos de Ollama a `FINAL/models/` usando la variable de entorno `OLLAMA_MODELS`. Sin embargo, el servicio estándar de Ollama no respeta esta variable en un script cliente. Para que funcione, el propio servicio `ollama serve` debe ser iniciado con esa variable de entorno.

---

## 2. Modelos en Uso Activo (No Borrar)

Esta es la lista de modelos que el proyecto `FINAL` referencia y que deben permanecer accesibles.

### Modelos Ollama Requeridos:
-   `tinyllama:1.1b`
-   `llama3.1:8b`
-   `all-minilm:latest`
-   `snowflake-arctic-embed2:latest`
-   `embeddinggemma:latest`

### Modelos FastEmbed Requeridos:
-   `BAAI/bge-small-en-v1.5`
-   `nomic-ai/nomic-embed-text-v1.5`
-   `jinaai/jina-embeddings-v3`

---

## 3. Bitácora de Acciones (Iniciada el 2026-02-03)

**Esta sección es el registro final de las acciones de limpieza.**

| Componente Aislado                                                                          | Razón de la Cuarentena                                      | Estado Final                                                 |
| ------------------------------------------------------------------------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------ |
| **`DEPRECATED_TO_REVIEW_20260203_docker-compose.yml`** en `.../ProyectoPizza/`               | Desactiva el contenedor antiguo.                              | **ELIMINADO PERMANENTEMENTE** (Acción no reversible)         |
| **`DEPRECATED_TO_REVIEW_20260203_volumes`** en `.../ProyectoPizza/`                          | Datos del contenedor antiguo.                               | **ELIMINADO PERMANENTEMENTE** (con `sudo`, acción no reversible) |
| **`DEPRECATED_TO_DELETE_20260203_FINAL-Original`** en `.../ProyectoPizza/`                   | Proyecto duplicado/backup.                                  | **ELIMINADO PERMANENTEMENTE** (Acción no reversible)         |
| **`DEPRECATED_TO_DELETE_20260203_venv`** en `.../qdrant_services/`                            | Entorno virtual de un proyecto antiguo.                     | **ELIMINADO PERMANENTEMENTE** (Acción no reversible)         |
| **`DEPRECATED_TO_REVIEW_20260203_chroma`** en `~/.cache/`                                    | Caché de una BBDD no usada en `FINAL`.                      | **ELIMINADO PERMANENTEMENTE** (Acción no reversible)         |
| **`DEPRECATED_TO_REVIEW_20260203_whisper`** en `~/.cache/`                                   | Caché de modelos de audio no usados.                        | **ELIMINADO PERMANENTEMENTE** (Acción no reversible)         |

---

## 4. Plan de Acción Restante

La limpieza de archivos y directorios redundantes ha finalizado. Las únicas tareas pendientes para completar la consolidación son:

1.  **Limpiar Modelos Ollama (Acción Manual):**
    -   Esta sigue siendo la tarea manual más importante para liberar espacio en `~/.ollama/`.
    -   Ejecuta `ollama list`.
    -   Para cada modelo que no esté en la "Lista de Requeridos" (Sección 2), ejecuta `ollama rm <nombre_del_modelo>`.

2.  **Limpiar la Papelera:**
    -   No olvides vaciar la papelera de reciclaje de tu sistema (`~/.local/share/Trash/files/`) si aún no lo has hecho.

El sistema de archivos está ahora limpio de los componentes que identificamos como innecesarios para el proyecto `FINAL`.
