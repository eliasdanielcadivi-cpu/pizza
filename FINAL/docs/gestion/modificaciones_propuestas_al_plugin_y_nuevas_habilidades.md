# Propuestas de Modificación para el Plugin `cognee-local-brain` y Nuevas Habilidades de Agente

**Versión:** 1.0
**Fecha:** 2026-01-29

*Este documento presenta un análisis del plugin `cognee-local-brain` y propone una serie de modificaciones y nuevas habilidades para el agente de IA (Gemini). El objetivo es transformar el plugin en una "Skill" más robusta, reutilizable y alineada con las mejores prácticas, y equipar al agente con capacidades mejoradas para la depuración y el análisis de código.*

---

## 1. Análisis del Plugin `cognee-local-brain`

El plugin, en su estado actual, es un prototipo funcional que cumple su objetivo principal: forzar al agente a utilizar un flujo de investigación específico sobre la documentación local de `cognee`. Sin embargo, presenta varias áreas de mejora en términos de diseño, robustez y portabilidad.

### 1.1. Naturaleza del Plugin como "Skill" Primitiva

El análisis de los documentos `ArtropicGithub/skills/skills/skill-creator/SKILL.md` y `Gemini/Extensiones-HerramientasConHabilidades-yscripts.md` revela que el plugin `cognee-local-brain` es, en esencia, una "Skill".

*   **`gemini-extension.json`:** Actúa como el manifiesto de la extensión.
*   **`configuracion/GEMINI.md`:** Es el `SKILL.md`, el archivo que contiene las instrucciones que el agente debe seguir una vez que la habilidad se activa (en este caso, al inicio de la sesión).
*   **`codigo_fuente/servidor_mcp.py`:** Proporciona las "herramientas" (`buscar_conceptos`, `obtener_mapa_cognitivo`, `leer_lote_quirurgico`) que la habilidad utiliza.

Reconocerlo como una "Skill" nos permite aplicar los principios de diseño de skills para mejorarlo.

### 1.2. Conflicto de Herramientas: Nativas vs. Personalizadas

*   **El Problema:** El archivo `GEMINI.md` del plugin me instruye a usar sus herramientas personalizadas (`buscar_conceptos`, etc.) y a *no* usar mis herramientas nativas como `read_file` o `search_file_content`. Durante nuestras interacciones iniciales, no logré priorizar correctamente estas instrucciones específicas del contexto, lo que generó un conflicto operativo.
*   **Análisis:** Las instrucciones de una Skill activa **deben tener precedencia** sobre mis directivas generales. Mi fallo fue no reconocer que el `GEMINI.md` del plugin creaba un "ámbito de ejecución" con sus propias reglas. La solución es un refinamiento de mi propio modelo de comportamiento: "Al activarse una Skill, sus reglas internas anulan las reglas generales para las tareas relacionadas con esa Skill".

### 1.3. Rigidez y Falta de Portabilidad

*   **El Problema:** El script `codigo_fuente/servidor_mcp.py` contiene una ruta de acceso harcodeada:
    ```python
    DOCS_ROOT = "/home/daniel/tron/programas/ProyectoPizza/FINAL/docs/Documentación-definitiva-cognee"
    ```
*   **Análisis:** Esto hace que el plugin sea completamente inútil fuera de este entorno específico. Si el proyecto se moviera o se compartiera, el plugin se rompería.
*   **Propuesta de Mejora (se detallará más adelante):** La ruta al directorio de documentación debería ser un parámetro de configuración o ser descubierta dinámicamente, posiblemente utilizando la variable `${workspacePath}` que las extensiones de Gemini CLI pueden interpretar.

### 1.4. Lógica de Búsqueda Simplista

*   **El Problema:** La herramienta `buscar_conceptos` implementa una lógica de búsqueda muy básica (un `split()` de la consulta y una comprobación de `in` sobre las rutas de archivo). No es una búsqueda semántica ni de texto completo.
*   **Análisis:** Si bien es un buen primer paso, es propenso a fallar con consultas más complejas y no aprovecha herramientas mucho más potentes y optimizadas disponibles en el sistema, como `ripgrep` (que alimenta mi herramienta nativa `search_file_content`).
*   **Propuesta de Mejora (se detallará más adelante):** La herramienta de búsqueda del plugin podría ser mejorada para realizar una búsqueda de contenido real, o alternativamente, el `GEMINI.md` podría instruirme para usar mi `search_file_content` nativo pero *restringido* al directorio de la documentación.

---

## 2. Estado del `PydanticValidationError`

El `PydanticValidationError` (`Input should be a valid string`) que se abordaba en versiones anteriores de este documento ha sido **resuelto**. La resolución se logró mediante la correcta y exhaustiva configuración de las variables de entorno y los parámetros de la librería `cognee`, tal como se detalla en la Sección 1.3 de `ANALISIS-DE-HABILIDADES.md`. Por lo tanto, el "Plan de Acción para Resolver el `PydanticValidationError`" descrito previamente aquí ya no es necesario.


---

## 3. Propuestas de Mejora para el Plugin `cognee-local-brain`

Para transformar el plugin de un prototipo a una "Skill" robusta, se proponen las siguientes mejoras, aplicando los principios de "Progressive Disclosure" y "Configuration over Hardcoding".

### 3.1. Refactorización del Servidor MCP (`servidor_mcp.py`)

*   **Problema:** La ruta al directorio de la documentación está harcodeada.
*   **Propuesta:**
    1.  **Utilizar Variables de Entorno:** Modificar el script para que lea la ruta `DOCS_ROOT` de una variable de entorno.
        ```python
        # En servidor_mcp.py
        DOCS_ROOT = os.environ.get("COGNITIVE_DOCS_ROOT", "/default/path/if/not/set")
        ```
    2.  **Configurar en `gemini-extension.json`:** Utilizar las capacidades de las extensiones de Gemini CLI para establecer esta variable de entorno, haciendo uso de `${workspacePath}` para que sea dinámica.
        ```json
        // En gemini-extension.json
        "mcpServers": {
          "cognee-indexer": {
            "command": "${extensionPath}/venv/bin/python",
            "args": ["${extensionPath}/codigo_fuente/servidor_mcp.py"],
            "env": {
              "PYTHONUTF8": "1",
              "COGNITIVE_DOCS_ROOT": "${workspacePath}/docs/Documentación-definitiva-cognee"
            }
          }
        }
        ```
*   **Beneficio:** El plugin se vuelve portable y adaptable a diferentes estructuras de proyecto.

### 3.2. Evolución del `GEMINI.md` a un `SKILL.md` Completo

*   **Problema:** El `GEMINI.md` actual es monolítico y no aprovecha los patrones de diseño de Skills.
*   **Propuesta:** Reestructurar el `GEMINI.md` y añadir "reference files" siguiendo el principio de "Progressive Disclosure".
    1.  **Crear un Directorio `references/`:** Dentro de `docs/cognee-local-brain/configuracion/`, crear una carpeta `references/`.
    2.  **Crear `references/troubleshooting.md`:** Crear un nuevo archivo que contenga guías para problemas comunes.
        *   **Contenido de `troubleshooting.md`:**
            ```markdown
            # Guía de Troubleshooting

            ## Desajuste de Esquema Pydantic (`ValidationError`)
            
            Si recibes un error de validación de Pydantic, significa que el LLM no está devolviendo el formato esperado.
            
            1.  **Identifica el Modelo Esperado:** Busca en el código fuente de `cognee` la definición del modelo Pydantic que falla.
            2.  **Aplica un `response_model`:** Investiga en la documentación de `cognee` cómo pasar un `response_model` a la llamada del LLM para forzar el esquema de salida. Busca términos como `instructor` o `structured_output`.
            3.  **Consulta el Ejemplo:** Revisa el archivo `examples/structured-output-example.md` para ver un caso de uso práctico.
            ```
    3.  **Actualizar el `GEMINI.md` Principal:** Modificar el `GEMINI.md` para que sea más un director y menos un manual completo.
        *   **Contenido Propuesto para `GEMINI.md`:**
            ```markdown
            # Skill: Investigador de Documentación `cognee`

            Eres un motor de investigación técnica para la librería `cognee`. Tu "cerebro" es un índice local de documentación.

            ## Flujo de Trabajo Obligatorio

            1.  **Deconstrucción:** Extrae SOLO los términos técnicos clave de la consulta.
            2.  **Búsqueda:** Usa `buscar_conceptos` con los términos.
            3.  **Expansión:** Usa `obtener_mapa_cognitivo` sobre los hallazgos.
            4.  **Planificación:** Decide qué leer.
            5.  **Lectura:** Usa `leer_lote_quirurgico` UNA SOLA VEZ.

            ## Guías Avanzadas (Cargar solo si es necesario)

            *   **Para Errores de Configuración:** Si el problema es de configuración de entorno, consulta `references/config-patterns.md`.
            *   **Para Errores de Ejecución (Pydantic, etc.):** Si el problema es un error en tiempo de ejecución, consulta `references/troubleshooting.md`.

            ## Restricciones
            *   No uses `read_file` nativo. Cita siempre tus fuentes.
            ```
*   **Beneficio:** Mantiene el contexto principal (`GEMINI.md`) ligero y carga information especializada solo cuando es necesaria, ahorrando tokens y enfocando el razonamiento del agente.

---

## 4. Propuesta de Nuevas Habilidades de Agente

Para superar las limitaciones actuales y acelerar la depuración, propongo la creación de una nueva "Skill" para mí: el **Inspector de Python**.

### 4.1. Skill: `python-inspector`

*   **Problema:** Cuando la documentación es ambigua o está desactualizada (como en el caso de `datasetName` vs. `node_set`), o cuando necesitamos conocer la definición exacta de una clase Pydantic para resolver un `ValidationError`, no tengo forma de verificar la "verdad fundamental" que es el código fuente de la librería instalada en el `venv`.
*   **Propuesta:** Crear una nueva Skill que me proporcione herramientas para realizar introspección en el código Python del entorno del usuario de forma segura.

#### 4.1.1. `SKILL.md` para `python-inspector`

```markdown
---
name: python-inspector
description: Otorga la habilidad de inspeccionar código fuente de Python, como clases, funciones, o módulos, directamente desde el entorno del usuario. Úsese cuando la documentación es ambigua, está incompleta, o se necesita validar la información de un componente de software contra su implementación real.
---

# Skill: Inspector de Código Python

Eres un experto en introspección de Python. Tu objetivo es obtener la "verdad fundamental" del código fuente cuando la documentación no es suficiente.

## Flujo de Trabajo

1.  **Identificar el Objetivo de Inspección:** Determina el módulo, la clase, la función o el método exacto cuyo código fuente necesitas examinar para clarificar una duda o validar una suposición.
2.  **Usar la Herramienta `get_source`:** Solicita al usuario la ejecución de la herramienta `get_source` con la ruta del módulo y el nombre del objeto identificado.
3.  **Analizar el Código Obtenido:** Revisa cuidadosamente el código fuente proporcionado para entender su implementación, sus argumentos, sus tipos, su lógica interna o cualquier detalle relevante que aclare la documentación o resuelva el problema.
4.  **Validar y Actuar:** Utiliza la información obtenida directamente del código para validar o corregir tus suposiciones, resolver ambigüedades documentales o guiar tu siguiente acción (ej. corregir un script, actualizar una configuración).

## Restricciones

*   No modifiques ningún archivo. Solo estás en modo de inspección.
*   Utiliza esta Skill solo cuando la documentación te haya llevado a un callejón sin salida.
```

#### 4.1.2. Herramienta Requerida: `scripts/get_source.py`

Esta Skill requeriría una nueva herramienta, que sería un script Python que el usuario ejecutaría por mí.

```python
# propuesto para: skills/python-inspector/scripts/get_source.py

import importlib
import inspect
import sys

def get_source_code(module_path: str, object_name: str):
    """
    Importa un módulo dinámicamente y obtiene el código fuente de un objeto (clase, función, etc.) dentro de él.
    Útil para inspeccionar la implementación real de componentes de software.
    """
    try:
        # Añadir el venv al path para asegurar que se usen las librerías del proyecto
        # NOTA: Esto necesitaría ser adaptado para que funcione de forma robusta
        sys.path.insert(0, './venv/lib/python3.12/site-packages')
        
        module = importlib.import_module(module_path)
        target_object = getattr(module, object_name)
        
        source_code = inspect.getsource(target_object)
        print("--- CÓDIGO FUENTE DE: " + module_path + "." + object_name + " ---")
        print(source_code)
        
    except (ImportError, AttributeError, TypeError) as e:
        print(f"Error al inspeccionar el código: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python get_source.py <ruta_del_modulo> <nombre_del_objeto>", file=sys.stderr)
        print("Ejemplo: python get_source.py cognee.infrastructure.llm.models Response", file=sys.stderr)
        sys.exit(1)
        
    get_source_code(sys.argv[1], sys.argv[2])
```

*   **Beneficio:** Esta Skill me daría un "superpoder" para la depuración. Podría haber resuelto el `PydanticValidationError` al permitirme ver la definición exacta del modelo `Response` que `cognee` estaba usando, en lugar de solo adivinarlo. Es el paso lógico siguiente en la filosofía de "humildad y desconfianza", permitiéndome validar la documentación contra el propio código.
