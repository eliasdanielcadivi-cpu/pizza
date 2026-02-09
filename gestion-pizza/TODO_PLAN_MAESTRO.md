# PLAN MAESTRO DE EJECUCIÓN - GEMINI

Este documento es una copia física del plan de acción que seguiré para cumplir con las misiones asignadas.

---

### **PARTE I: FINALIZAR LA MISIÓN 'VALIDACIÓN DE CAUSALIDAD REAL'**

-   [ ] **Fase 1: Ejecución de la Prueba Final (PocketBase -> Cognee -> Qdrant)**. Ejecutaré el script `test-cognee-triples.py` que ya contiene la lógica de contingencia. Esto validará el flujo `Cognee -> Qdrant` incluso si la conexión con PocketBase falla, desbloqueando la misión. El comando será: `./BD/cognee/venv/bin/python ./BD/cognee/gestion/test-cognee-triples.py`.

-   [ ] **Fase 2: Análisis de Resultados y Documentación de Batalla**. Analizaré la salida de la ejecución anterior.
    -   **Si es exitosa:** Actualizaré el archivo `BD/cognee/LEEME.md` para documentar el flujo de trabajo correcto y validado, estableciendo el procedimiento canónico para el procesamiento de conocimiento.
    -   **Si falla (por incompatibilidad con Qdrant):** Crearé el archivo `BD/cognee/manual-personal/errores-de-entrelazamiento.md` y detallaré el nuevo error encontrado, la traza completa y una hipótesis diagnóstica.

-   [ ] **Fase 3: Creación del Informe de Misión Detallado**. Generaré el informe final en `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/Informe.md`. Este documento consolidará:
    -   El objetivo original de la misión.
    -   Un resumen de la bitácora de operaciones (pasos ejecutados).
    -   Un análisis de la anomalía crítica de PocketBase (`HTTP 404`).
    -   El resultado final de la Fase 1 y las acciones tomadas en la Fase 2.
    -   Una conclusión sobre el estado de la 'Memoria Unificada'.

---

### **PARTE II: PREPARACIÓN Y EJECUCIÓN DEL RESPALDO EN GITHUB**

-   [ ] **Fase 4: Estudio del Protocolo de Control de Versiones TRON**. Para garantizar una operación segura y sin modificar herramientas existentes, estudiaré a fondo los siguientes archivos:
    -   `@/home/daniel/tron/programas/ProyectoPizza/.claude/CLAUDE.md` y `@/home/daniel/tron/programas/ProyectoPizza/TRON/LEEME_TRON.md` para comprender la filosofía operativa.
    -   `@/home/daniel/tron/programas/ProyectoPizza/TRON/CORE/despachador.py` para entender cómo se invocan las herramientas.
    -   `@/home/daniel/tron/programas/ProyectoPizza/TRON/CORE/herramientas/gestion_git.py` para conocer las funciones exactas de `crear_punto_restauracion` y `respaldo_nube`.

-   [ ] **Fase 5: Ejecución del Respaldo Seguro en GitHub**. Siguiendo el protocolo 'Nativo Primero' y de forma no destructiva:
    -   **Paso 5.1 (Verificación):** Ejecutaré `git status` para tener un estado claro de la rama actual y los cambios.
    -   **Paso 5.2 (Punto de Restauración):** Usaré el despachador para crear un commit seguro: `python3 TRON/CORE/despachador.py guardar "Fin de Misión: Validación de Causalidad y Preparación para Sincronización"`. Esto utilizará la herramienta `gestion_git.py` de forma segura.
    -   **Paso 5.3 (Sincronización con la Nube):** Usaré el despachador para subir los cambios al remoto: `python3 TRON/CORE/despachador.py nube`. Confirmaré que la salida indica una sincronización verificada. No se cambiarán ramas ni se forzarán cambios.

-   [ ] **Fase 6: Documentación de la Herramienta Git para Gemini**. Crearé un archivo `gestion-pizza/GEMINI.md`. En este archivo, documentaré de manera concisa y con bajo consumo de tokens cómo utilizar la herramienta `gestion_git.py` a través del `despachador.py`, explicando los comandos `guardar` y `nube` para futuras referencias.

---

**Constraint Permanente:** No instalaré ningún paquete o dependencia fuera de los entornos virtuales (`.venv`) designados en el proyecto sin solicitar y recibir tu permiso explícito.
