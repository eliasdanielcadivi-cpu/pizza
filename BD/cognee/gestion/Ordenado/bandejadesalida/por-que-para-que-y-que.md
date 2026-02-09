# Informe de Situación y Análisis de Causalidad: Flujo de Datos Cognitivos

**Fecha:** 2026-01-21
**Autor:** Asistente de IA Gemini
**Ruta:** `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/por-que-para-que-y-que.md`

---

## Resumen Ejecutivo

La misión actual es validar la integridad del flujo de procesamiento de conocimiento, un proceso crítico para la "Memoria Unificada" del Proyecto Pizza. Las pruebas han fracasado sistemáticamente debido a dos síntomas interconectados:

1.  **Error de Conexión del LLM:** Un error persistente de "País no soportado" bloquea el procesamiento, incluso al cambiar de proveedor de API (DeepSeek, OpenRouter).
2.  **Consumo Excesivo de Recursos:** Los intentos fallidos de conexión provocan bucles de reintento que saturan la CPU y la RAM, llevando a una degradación del rendimiento del sistema.

Este informe postula que la causa raíz no es el proveedor del LLM en sí, sino una incompatibilidad o configuración defectuosa en la capa de abstracción `litellm`, utilizada por `cognee` para comunicarse con los modelos. La estrategia actual ha sido ineficaz. Se propone un **reinicio metodológico**, abandonando los intentos de configuración externa y adoptando un enfoque de "caja blanca": modificar el código para forzar el uso de componentes locales y configuraciones explícitas, probando cada pieza del flujo de forma aislada antes de la integración final.

---

## 1. Misión: ¿Qué, Cómo, Por Qué y Para Qué?

**¿QUÉ ESTAMOS HACIENDO?**
Estamos intentando ejecutar un script de prueba (`test-cognee-triples.py` y sus sucesores refactorizados) que valida una tubería de datos fundamental para el proyecto.

**¿PARA QUÉ? (El Propósito Final)**
El objetivo es construir y validar una **Memoria Cognitiva Unificada**. A diferencia de una base de datos tradicional que solo almacena y recupera datos, este sistema debe **comprender** la información. El propósito es que la IA pueda razonar sobre los datos, conectando conceptos que no están explícitamente vinculados. Por ejemplo, entender cómo un cambio en el precio de un ingrediente (dato A) afecta a una receta (dato B) y a la satisfacción del cliente (dato C).

**¿CÓMO DEBERÍA FUNCIONAR? (La Arquitectura)**
El flujo de datos está diseñado para imitar un proceso de cognición, moviéndose a través de componentes especializados:

1.  **PocketBase (La Fuente de la Verdad / El Notario):**
    *   **Ruta:** Contenedor Docker `pizza_pocketbase`, con datos en `/home/daniel/tron/programas/ProyectoPizza/volumes/pb_data`.
    *   **Rol:** Actúa como la base de datos relacional. Almacena la "materia prima": textos, registros, hechos iniciales que necesitan ser procesados. En nuestra prueba, es la fuente del registro de la colección `system_knowledge`.

2.  **Script de Orquestación (Nuestros `*_handler.py`):**
    *   **Ruta:** `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/pruebas_flujo/`
    *   **Rol:** Actúa como el sistema nervioso central de la prueba. Extrae datos de PocketBase, los pasa a Cognee para su procesamiento, y luego envía el resultado a Qdrant.

3.  **Cognee (El Cerebro Relacional):**
    *   **Ruta:** Biblioteca de Python, ejecutada dentro del entorno virtual en `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/`.
    *   **Rol:** Es el corazón del sistema. Su trabajo es "cognificar" el texto crudo:
        *   **Fase de Embeddings:** Convierte el texto en vectores numéricos (incrustaciones) que capturan su significado semántico. **Este paso requiere un Modelo de Embeddings.**
        *   **Fase de Grafo:** Utiliza un Modelo de Lenguaje Grande (LLM) para identificar entidades (p. ej., "Pizza", "Queso") y las relaciones entre ellas ("contiene"), construyendo un grafo de conocimiento.

4.  **Qdrant (La Memoria a Largo Plazo):**
    *   **Ruta:** Contenedor Docker `pizza_qdrant`, con datos en `/home/daniel/tron/programas/ProyectoPizza/volumes/qdrant_storage`.
    *   **Rol:** Almacena los vectores y el grafo generados por Cognee. Permite búsquedas semánticas increíblemente rápidas ("encuéntrame cosas que se parezcan a esto") y la navegación de las relaciones del grafo.

5.  **Redis (La Memoria a Corto Plazo / Reflejos):**
    *   **Ruta:** Contenedor Docker `pizza_redis`.
    *   **Rol:** Actúa como una caché ultrarrápida. Según la documentación de `cognee`, es ideal para almacenar información de contexto inmediato (como un chat en curso) antes de que sea procesada y consolidada en la memoria a largo plazo de Qdrant.

---

## 2. Análisis del Problema Raíz

Mis intentos anteriores se basaron en la suposición de que el error era una simple configuración incorrecta de la clave API o de la URL del endpoint. Esta suposición ha demostrado ser falsa.

**Hipótesis Principal: Configuración Defectuosa de `litellm` por `cognee`**

El problema no es la clave de API ni el proveedor, sino la capa intermedia que `cognee` utiliza: `litellm`.

*   **¿Qué es `litellm`?** Es una biblioteca que actúa como un "traductor universal" para más de 100 servicios de LLM. Permite a los desarrolladores escribir código una vez y cambiar entre OpenAI, Anthropic, DeepSeek, etc., con solo cambiar un parámetro.

*   **¿Dónde está el fallo?** El error `litellm.APIError: APIError: OpenAIException - Country, region, or territory not supported` es la clave. Aunque usamos una clave de OpenRouter, el tipo de excepción es `OpenAIException`. Esto sugiere fuertemente que `litellm`, por la configuración por defecto de `cognee`, sigue intentando formatear la solicitud como si fuera para la API de OpenAI, o está contactando un endpoint que, aunque no sea de OpenAI, responde con el mismo código de error de restricción geográfica. Mis intentos de forzar la URL base con variables de entorno (`OPENAI_API_BASE_URL`) no funcionaron, lo que indica que la configuración de `cognee` tiene mayor precedencia y está sobreescribiendo estos valores.

*   **Impacto en los Recursos (RAM/CPU):** La biblioteca `litellm` está configurada para reintentar la conexión varias veces al fallar. Los logs muestran 5 intentos fallidos (`<generation number="1...5">`). Este bucle de `solicitud -> fallo -> reintento`, repetido a alta velocidad, consume una cantidad significativa de CPU y RAM, lo que explica la ralentización que observaste y que te obligó a detenerme. **No es una fuga de memoria, es un agotamiento de recursos por un estado de fallo persistente.**

---

## 3. Nueva Estrategia: Del "Caja Negra" al "Caja Blanca"

Debemos abandonar el enfoque de ajustar parámetros desde fuera y empezar a modificar el comportamiento desde dentro. La nueva estrategia se basa en el principio de **eliminar las dependencias de red externas siempre que sea posible** para probar los componentes de forma aislada.

1.  **Fase 1: Aislar y Validar los Embeddings (Eliminar la Red)**
    *   **Problema:** La primera llamada de red que hace `cognee` es para generar los embeddings del texto.
    *   **Solución:** Modificaré `cognee_handler.py` para forzar a `cognee` a usar un modelo de embeddings local, que se ejecuta en la CPU y no requiere conexión a internet. Utilizaremos un modelo estándar de la biblioteca `sentence-transformers` como `"all-MiniLM-L6-v2"`. Esto nos permitirá verificar si la primera mitad del proceso de `cognify` funciona sin ningún tipo de bloqueo de red.

2.  **Fase 2: Aislar y Validar la Generación del Grafo**
    *   **Problema:** Una vez que los embeddings funcionen, `cognify` todavía necesita un LLM para la extracción de entidades y relaciones.
    *   **Solución:** Con los embeddings funcionando localmente, el único punto de fallo de red restante será la generación del grafo. En esta fase, re-introduciremos la conexión a OpenRouter, pero esta vez, al haber resuelto la primera mitad del problema, podremos centrarnos exclusivamente en la configuración del LLM generativo, sabiendo que el resto del pipeline es sólido. Si la configuración explícita en el código no funciona, investigaremos si `cognee` permite especificar un LLM local para esta tarea también.

3.  **Fase 3: Integración Final y Prueba Completa**
    *   Una vez que ambas partes de `cognify` funcionen (embeddings locales y generación de grafos con OpenRouter), ejecutaremos el script de pipeline completo (`run_full_pipeline.py`) para validar el flujo de extremo a extremo: desde la lectura en PocketBase hasta la escritura final en Qdrant.

4.  **Fase 4: Creación del Informe Final**
    *   Al concluir con éxito las pruebas, crearé el informe de situación final que solicitaste, documentando la solución, los hallazgos y el estado funcional de la arquitectura.

Este enfoque metódico nos permitirá identificar y resolver el punto exacto de fallo, restaurar la funcionalidad del flujo de datos y, finalmente, completar la misión. Procedo a actualizar mi plan de tareas interno para reflejar esta nueva estrategia.
