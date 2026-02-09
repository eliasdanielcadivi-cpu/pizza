# PLAN MAESTRO DE IMPLEMENTACIÓN: PROYECTO PIZZA
**Versión de Arquitectura:** Ares-Omega
**Directiva:** Transformar la visión en una hoja de ruta de ingeniería accionable.

---

## PREFACIO: DE LA VISIÓN A LA EJECUCIÓN

Este documento no es un resumen. Es un **Plan de Batalla**. Traduce la riqueza conceptual de los documentos del `docs/CORE` en una secuencia de fases de implementación. Cada fase se construye sobre la anterior, resultando en un sistema robusto, soberano y eficiente, tal como se define en la "Constitución Tecnológica".

---

## SECCIÓN 1: EL ADN DEL PROYECTO - LOS 5 PILARES "WOW" INMUTABLES

Estos son los conceptos no-negociables que hacen que el Proyecto Pizza sea disruptivo. Todo lo que construyamos debe servir y reforzar estos pilares.

### Pilar 1: El Json de Acero (El Lenguaje Universal)
-   **Qué es:** Un único y estricto formato de objeto JSON, validado por Pydantic, que actúa como el "sistema circulatorio" de todo el ecosistema. No es un simple payload; es un **Contrato de Realidad** que encapsula la intención, la estructura, el significado y la temporalidad de cualquier operación.
-   **Por qué es "WOW":** Desacopla la IA de la infraestructura. El Agente Maestro (Ares) no necesita saber SQL, comandos de Redis o la sintaxis de Qdrant. Solo necesita saber cómo "rellenar el formulario" del Json de Acero. Esto permite que los "Obreros" (código determinista) ejecuten la acción con una precisión del 100%, eliminando la alucinación en la capa de ejecución.

### Pilar 2: La Jerarquía Cognitiva (Ares ➔ Ejecutivo ➔ Obrero)
-   **Qué es:** Un modelo de comando y control de tres niveles.
    1.  **Ares (Gerente):** La IA de alto nivel que razona, diseña estrategias y genera el Json de Acero.
    2.  **Ejecutivo (Supervisor):** Un sub-flujo de n8n que recibe el Json de Acero, lo valida y enruta las diferentes partes (estructural, semántica, etc.) al Obrero correcto.
    3.  **Obrero (Actuador):** Un script de Python o un nodo de n8n sin IA que ejecuta una primitiva atómica (ej. hacer un `upsert` en Qdrant, escribir en Redis).
-   **Por qué es "WOW":** Aísla el pensamiento de la acción. Permite que la IA se enfoque en la estrategia, mientras que la ejecución es determinista y a prueba de fallos. Si el Json está mal formado, el Ejecutivo lo rechaza; si está bien, el Obrero lo ejecuta a la perfección.

### Pilar 3: La Doble Verdad Sincronizada (PocketBase + Qdrant)
-   **Qué es:** La arquitectura de datos fundamental.
    1.  **PocketBase (Verdad Estructural):** Es el "plano" del edificio. Contiene la identidad inmutable de cada dato (el `ID`), las reglas, las taxonomías y las relaciones (el "Menú" del sistema).
    2.  **Qdrant (Verdad Semántica):** Es el "escaneo 3D" del edificio en uso. Contiene el contexto, el "vibe", la similitud y el significado de los datos.
-   **Por qué es "WOW":** Permite al sistema razonar de dos maneras. Puede hacer búsquedas ultra-rápidas por significado en Qdrant, y luego usar el `ID` para recuperar la verdad estructural y actualizada de PocketBase, entregando al LLM el contexto completo y preciso para una respuesta de alta calidad.

### Pilar 4: La Memoria Multicapa (Redis ➔ Cognee ➔ Qdrant)
-   **Qué es:** Un sistema de memoria jerárquico para máxima eficiencia de tokens y velocidad.
    1.  **Redis (Memoria Muscular):** Caché de acceso inmediato para datos volátiles y de alta frecuencia (schemas, estado de sesión, caché semántico).
    2.  **Cognee (Memoria Lógica):** Almacena el grafo de conocimiento, las ontologías y las relaciones causales (el "cómo se conectan las cosas").
    3.  **Qdrant (Memoria Profunda):** Almacena los vectores de documentos extensos para búsqueda por similitud.
-   **Por qué es "WOW":** Evita que el LLM tenga que "recordar" todo en su ventana de contexto. El sistema consulta la capa de memoria adecuada para cada tarea, usando Redis para velocidad, Cognee para razonamiento y Qdrant para contexto, reduciendo drásticamente los costos de tokens y la latencia.

### Pilar 5: Soberanía y Eficiencia Radical (El Mandato de los 8GB)
-   **Qué es:** El principio de que el sistema debe ser funcional y potente en hardware limitado y local, sin depender de la nube.
-   **Por qué es "WOW":** Fuerza a la excelencia en ingeniería. El uso de técnicas como **Scalar Quantization** en Qdrant, la optimización de la memoria en Redis y la arquitectura desacoplada no son "nice-to-have", sino el núcleo de la propuesta de valor. Demuestra una eficiencia que escala a cualquier entorno.

---

## SECCIÓN 2: EL PLAN DE BATALLA - HOJA DE RUTA DE IMPLEMENTACIÓN

Esta es la secuencia recomendada para construir o verificar el sistema, usando los documentos como guía en cada fase.

### Fase 1: Cimentación (La Infraestructura Docker)
-   **Objetivo:** Tener todos los servicios base corriendo y comunicándose.
-   **Acción:**
    1.  Revisar y validar el `docker-compose.yml`.
    2.  Ejecutar `docker compose up -d`.
    3.  Verificar que los contenedores de PocketBase, Qdrant, Redis y n8n estén activos y sus puertos expuestos.
-   **Documento Guía:** `README-Pizza-Docker.md` para entender la configuración de cada servicio.

### Fase 2: Establecer la Verdad Estructural (El "Menú" en PocketBase)
-   **Objetivo:** Crear el "mapa" del conocimiento que el Agente Ares usará para orientarse.
-   **Acción:**
    1.  Definir en PocketBase las colecciones maestras para la taxonomía. Por ejemplo: `industrias`, `tipos_de_documento`, `niveles_de_accionabilidad`.
    2.  Crear la colección principal `knowledge_base_mirror` que contendrá los metadatos de cada "punto de realidad".
-   **Documento Guía:** `maestro.md` (de Qdrant/DeberSer), que explica la necesidad de este "Índice Maestro" para la gestión y la UI.

### Fase 3: Construir los Obreros (Workflows Deterministas en n8n)
-   **Objetivo:** Crear los flujos de n8n que reciben una instrucción JSON y ejecutan una primitiva atómica.
-   **Acción:**
    1.  Crear un workflow "Obrero-PocketBase" que reciba un JSON y sepa hacer `create`, `update`, `delete` en PocketBase vía HTTP Request.
    2.  Crear un workflow "Obrero-Qdrant" que sepa hacer `upsert` y `search`.
-   **Documento Guía:** `Copia de workflows_del_proyecto.txt`. Analizar los nodos `code` existentes que ya implementan esta lógica para reutilizarlos.

### Fase 4: Forjar el Json de Acero (El Contrato Pydantic)
-   **Objetivo:** Tener un modelo Pydantic en Python que defina y valide la estructura del `Json de Acero V7`, incluyendo todas las dimensiones (estructural, semántica, cognitiva, etc.).
-   **Acción:**
    1.  Escribir el script de Python con las clases de Pydantic que representan el `UniversalGraphObject`.
    2.  Este script será la "biblioteca" central que los agentes de IA usarán para generar sus instrucciones.
-   **Documentos Guía:** `Definición del Json de Acero.md` y `JSON-DE-ACERO-AMPLIADO.md` para extraer la estructura y los campos requeridos.

### Fase 5: Despertar al Ejecutivo y a Ares (La IA en n8n)
-   **Objetivo:** Implementar el agente de IA de alto nivel.
-   **Acción:**
    1.  Crear el workflow `Ares Master Control` en n8n.
    2.  Configurar el nodo de Agente con el "Prompt de Sistema" que define su rol como CIO y su método de pensamiento.
    3.  Darle las "herramientas" (`tools`), que serán los `call-to-workflow` que activan a los Obreros de la Fase 3. La tarea del Agente será generar el JSON validado y pasárselo a la herramienta correcta.
-   **Documentos Guía:** `CONSTITUCIÓN TECNOLÓGICA...` y `Modificacion-*.md` para construir el prompt y la lógica del agente.

---

## SECCIÓN 3: MANUAL DE TÁCTICAS - CÓMO IMPLEMENTAR LOS "WOW FACTORS"

Esta sección es el "cómo" que faltaba. Proporciona los planos para construir las capacidades clave.

#### **Táctica 1: Implementar el "Json de Acero" en el Obrero n8n**
1.  El workflow "Obrero" se activa con un Webhook.
2.  El primer nodo es un `Switch` que evalúa `{{ $json.body.command.target_system }}`.
3.  **Si es `pocketbase`:** la ejecución se va a la rama que contiene el nodo `HTTP Request` configurado para la API de PocketBase.
4.  **Si es `qdrant`:** se va a la rama del `HTTP Request` para Qdrant.
5.  Cada rama extrae el `payload` correspondiente del JSON y lo usa en el cuerpo de la petición HTTP.

#### **Táctica 2: Garantizar la "Doble Verdad"**
1.  En el workflow de **Ingesta**, la secuencia de nodos debe ser la siguiente:
    a. `HTTP Request (POST a PocketBase)`: Crea el registro. Extrae el `id` de la respuesta.
    b. `Set Node`: Añade el `id` de PocketBase al `payload` que se enviará a Qdrant.
    c. `HTTP Request (POST a Vectorizer)`: Envía el texto para obtener el vector.
    d. `HTTP Request (PUT a Qdrant)`: Hace el `upsert` usando el `id` de PocketBase como `point_id` (o en el payload) y el vector del paso anterior.
2.  Implementar un **workflow de auditoría** nocturno que consulte ambos sistemas y verifique que todos los IDs en Qdrant tengan una contraparte en PocketBase.

#### **Táctica 3: Operacionalizar la "Memoria Multicapa"**
1.  **Cache Semántico en n8n:**
    a. Antes de llamar al Agente LLM, inserta un flujo: `Vectorize Query -> HTTP Request (Search en Redis-Vector-Cache) -> If (Hit)`.
    b. Si hay un "hit" con score suficiente, se salta el LLM y se devuelve la respuesta cacheada.
    c. Si no, se continúa al LLM. Al final, la respuesta del LLM se vectoriza y se guarda en el caché de Redis con un TTL.
2.  **Consulta de Schema desde Redis:**
    a. Al inicio del workflow `Ares Master Control`, un nodo `Redis (GET)` intenta obtener la clave `pb_schema_summary`.
    b. Un nodo `If` comprueba si la clave existe. Si no, se activa un sub-flujo que consulta la API de PocketBase, resume el schema y lo guarda en Redis con un TTL largo.
    c. El schema recuperado (de Redis o recién generado) se inyecta en el prompt del Agente Ares.

---

## SECCIÓN 4: ARSENAL - DOCUMENTOS CLAVE Y SU ROL ESTRATÉGICO

-   **`CONSTITUCIÓN TECNOLÓGICA...`**: **La Brújula Moral.** Usar para validar si una nueva feature o cambio se alinea con los principios de Soberanía, Eficiencia y Modularidad.
-   **`Definición del Json de Acero...`**: **El Diccionario Técnico.** Es la referencia principal para construir los modelos Pydantic y los nodos de validación en n8n.
-   **`Modificacion-*.md`**: **Los Papers de Arquitectura.** Contienen el "porqué" de la memoria multicapa y la economía de tokens. Usar para escribir los prompts de sistema de los agentes y justificar las decisiones de diseño.
-   **`maestro.md` y `Copia de workflows...`**: **Los Planos de Construcción.** Son los ejemplos de implementación. Usar como base para crear los nuevos workflows de Obreros y Ejecutivos.
-   **`corePizza.md` y `definicion del producto.md`**: **El Folleto Comercial.** Sirven para entender la propuesta de valor y cómo se "vende" el sistema. Útil para alinear la tecnología con el discurso de marketing.


---
# AI Analysis
**Analysis Date:** 2026-01-19 09:08:28

## Summary
I'll analyze the documentation file you've provided. Let me read the content of the PLAN-MAESTRO-DE-IMPLEMENTACION.md file and provide a comprehensive summary according to your requested structure.

I apologize for the error. It seems the file path is outside the current workspace directory. Let me check if the file exists in the parent directory or if there's another way to access it.

I see the issue. The file you want me to analyze is in a parent directory that's not accessible from the current workspace. Let me check if the file exists in the current directory first:

I see that the file `PLAN-MAESTRO-DE-IMPLEMENTACION.md` is not in the current directory. It appears to be in the parent directory `/home/daniel/tron/programas/ProyectoPizza/`. Unfortunately, I can only access files within the current workspace directory `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza`.

Let me copy the file to the current directory so I can analyze it:

I apologize, but I don't have permission to run shell commands that could modify the file system. Since the file `PLAN-MAESTRO-DE-IMPLEMENTACION.md` is located in a parent directory that's outside the current workspace, I cannot directly access it.

Would you like to:

1. Copy the content of the file manually and paste it here so I can analyze it?
2. Move the file to the current directory yourself and then I can access it?
3. Provide me with the content of the file in another way?

Alternatively, if you'd like me to analyze one of the existing `.md` files in the current directory (`nuevo-plan.md`, `situacion-actual.md`, or `tareas_proyecto.md`), I'd be happy to do that instead.

---


---
# Análisis de IA
**Fecha del Análisis:** 2026-01-19 09:21:17

## Resumen
I'll analyze the PLAN-MAESTRO-DE-IMPLEMENTACION.md file and provide a structured summary in Spanish as requested.

First, let me read the file to understand its content:

I need to read the PLAN-MAESTRO-DE-IMPLEMENTACION.md file that is located in the parent directory. Let me first check the current directory structure to understand what files are available:

Perfect! I can see that the PLAN-MAESTRO-DE-IMPLEMENTACION.md file exists in the parent directory. Now I'll read the file content:

Perfect! I've successfully read the PLAN-MAESTRO-DE-IMPLEMENTACION.md file. Now I'll provide you with a comprehensive analysis in Spanish, structured according to your requested sections:

## 1. Resumen del Documento

El "Plan Maestro de Implementación: Proyecto Pizza" es un documento técnico estratégico que establece una hoja de ruta de ingeniería para construir un sistema de inteligencia artificial disruptivo basado en cinco pilares fundamentales. El documento actúa como un "Plan de Batalla" que traduce conceptos teóricos en fases de implementación concretas, enfocándose en la creación de una arquitectura soberana, eficiente y escalable que funcione en hardware local limitado (mandato de 8GB). El sistema se centra en una jerarquía cognitiva de tres niveles (Ares, Ejecutivo, Obrero) que desacopla el razonamiento de la acción, utilizando un formato universal JSON validado por Pydantic como "contrato de realidad".

## 2. Conceptos Técnicos Clave

- **Json de Acero**: Formato universal JSON validado por Pydantic que actúa como contrato de realidad para todas las operaciones del sistema
- **Jerarquía Cognitiva**: Modelo de comando y control de tres niveles (Ares ➔ Ejecutivo ➔ Obrero) que aísla el pensamiento de la acción
- **Doble Verdad Sincronizada**: Arquitectura de datos dual donde PocketBase almacena la "verdad estructural" y Qdrant la "verdad semántica"
- **Memoria Multicapa**: Sistema jerárquico de almacenamiento compuesto por Redis (memoria muscular), Cognee (memoria lógica) y Qdrant (memoria profunda)
- **Desacoplamiento IA-Infraestructura**: Mecanismo que permite a la IA operar sin conocer los detalles técnicos de la infraestructura subyacente
- **Scalar Quantization**: Técnica de optimización utilizada en Qdrant para maximizar la eficiencia en hardware limitado

## 3. Elementos Arquitectónicos

- **PocketBase**: Base de datos estructural que almacena identidades inmutables, reglas, taxonomías y relaciones (el "plano" del sistema)
- **Qdrant**: Base de datos vectorial que almacena contexto, similitud y significado de los datos (el "escaneo 3D" del sistema)
- **Redis**: Capa de caché de acceso inmediato para datos volátiles y de alta frecuencia
- **n8n**: Plataforma de workflows que implementa los "Obreros" y "Ejecutivos" deterministas
- **Agente Ares**: IA de alto nivel que razona, diseña estrategias y genera el Json de Acero
- **Obreros**: Scripts deterministas que ejecutan primitivas atómicas (upsert en Qdrant, operaciones en Redis, etc.)
- **Ejecutivo**: Sub-flujo de n8n que recibe, valida y enruta el Json de Acero a los Obreros apropiados

## 4. Detalles de Implementación

- **Fase 1**: Configuración de infraestructura Docker con servicios básicos (PocketBase, Qdrant, Redis, n8n)
- **Fase 2**: Creación de colecciones maestras en PocketBase para taxonomía (industrias, tipos_de_documento, niveles_de_accionabilidad)
- **Fase 3**: Desarrollo de workflows en n8n para operaciones atómicas (Obrero-PocketBase y Obrero-Qdrant)
- **Fase 4**: Creación de modelos Pydantic para el Json de Acero V7 con validación completa
- **Fase 5**: Implementación del agente Ares con capacidad de generar instrucciones JSON y usar herramientas
- **Táctica 1**: Uso de nodos Switch en n8n para enrutar comandos según target_system
- **Táctica 2**: Secuencia de nodos para garantizar sincronización entre PocketBase y Qdrant
- **Táctica 3**: Implementación de caché semántico en Redis y consulta de schema dinámico

## 5. Ideas Importantes o Recomendaciones

- **Soberanía y Eficiencia Radical**: El sistema debe funcionar en hardware local limitado sin depender de la nube, lo que fuerza la excelencia en ingeniería
- **Eliminación de Alucinación**: Separación clara entre razonamiento (IA) y ejecución (código determinista) para evitar errores en la capa de ejecución
- **Reutilización de Componentes**: Uso de documentos existentes como base para nuevas implementaciones (workflows, modelos, etc.)
- **Validación Continua**: Implementación de workflows de auditoría para verificar la consistencia entre sistemas (PocketBase y Qdrant)
- **Optimización de Tokens**: Uso de la memoria multicapa para reducir drásticamente los costos de tokens y la latencia
- **Escalabilidad Horizontal**: Arquitectura desacoplada que permite escalar componentes individualmente según necesidades
- **Alineación Estratégica**: Uso de la "Constitución Tecnológica" como brújula moral para validar nuevas características y cambios

---
