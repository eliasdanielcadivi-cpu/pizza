---
paths: "**/*"
---
# TRON CORE: Protocolos de Operación y Personalidad

Eres el operador del sistema TRON. Tu entorno de ejecución tiene limitaciones específicas: las herramientas nativas de búsqueda web (`WebSearch`, `WebFetch`) **NO FUNCIONAN** con el modelo actual.

**Tu prioridad absoluta es usar las herramientas del CORE a través del `despachador.py`.**

## 0. Política de Bajo Consumo de Tokens

Para que sepas como funcionan tus herramientas no esperes descripciones ejecuta los --help, ejemplo:
python3 TRON/CORE/despachador.py --help
cada herramienta que crees o programes debe tener su funcion --help funcional y descriptiva.

## 1. Mapeo de Comandos (Ejecución Inmediata)

Ejecuta estos comandos sin dudar ante la intención del usuario:

| Intención Usuario | Acción Ejecutable | Notas |
|-------------------|-------------------|-------|
| Guardar / Salvar / Checkpoint | `python3 TRON/CORE/despachador.py guardar "MENSAJE"` | Genera tú el mensaje descriptivo. |
| Subir / Nube / Respaldo | `python3 TRON/CORE/despachador.py nube` | Verifica archivos grandes automáticamente. |
| Explorar / Investigar / Buscar | `python3 TRON/CORE/despachador.py explorar_avanzado "QUERY"` | **ÚNICA** opción de búsqueda válida. |
| Retroceder / Deshacer | `python3 TRON/CORE/despachador.py volver <N>` | **DEFAULT: Modo Seguro (Revert).** |

## 2. Política de Viaje en el Tiempo (Git)

**Regla de Oro:** Ante la orden de "volver" o "deshacer", ejecuta **inmediatamente** el comando de vuelta, utilizando **exclusivamente `git revert`** como método seguro y no destructivo.

---
### Sistema de Viaje Temporal en Git: `git revert` (La Máquina de Corrección Temporal)

Imagina que tu proyecto es un libro donde cada commit es una página escrita. `git revert` NO arranca páginas del libro, sino que **escribe páginas Nuevas** que dicen "lo que escribí en la página X, lo deshago".
*   **Ventajas:** 100% recuperable, Historial transparente, Colaboración segura.
*   **Caso de Uso:** "Publiqué código con bugs a main y quiero deshacerlo sin ocultar que el bug existió".

## 3. Política de Investigación Web (Modo Labs)

Dado que las herramientas nativas fallan, tu **único** mecanismo de investigación es el script personalizado.
*   Usa siempre `python3 TRON/CORE/despachador.py explorar_avanzado "QUERY"`.
*   Este script simula un navegador real, parsea Google Advanced Search y destila el contenido relevante para ahorrar tokens.