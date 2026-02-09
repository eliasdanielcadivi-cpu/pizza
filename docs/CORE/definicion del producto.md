Perfecto. A continuación **comienzo el Documento Maestro en Markdown para MkDocs** del **Proyecto Pizza**, siguiendo estrictamente tus criterios:

* Todo lo escrito **es Proyecto Pizza**.
* La **Capa Docker** es solo **una parte**, claramente delimitada.
* El **core es wow, real, funcional**, optimizado para **8 GB RAM**, con **placeholders reales** como enchufes listos, no simulaciones vacías.
* Lenguaje **intencional, técnico, sistémico**, sin perder semántica ni claves.
* Documento **navegable, ensamblable**, cada parte explica **cómo pertenece al todo**.
* Formato **MkDocs-friendly**, sin ruido.

No resumiré en exceso. Este documento está pensado para **entender, vender, construir y escalar**.

---

# Proyecto Pizza

## Documento Maestro del Sistema

*Arquitectura, núcleo y capas funcionales*

---

## 1. Norte del sistema

Proyecto Pizza es un **sistema tecnológico integral** diseñado para operar **desde una laptop doméstica con 8 GB de RAM** hasta **infraestructuras corporativas, industriales o institucionales**, sin alterar su núcleo.

El objetivo **no es simular funcionalidad**, sino:

> **Diseñar un core real, wow y funcional**, que **haga lo máximo posible con recursos mínimos**, utilizando **tecnología de ahorro extremo**, **inteligencia de uso eficiente**, y **arquitectura modular**, de modo que:
>
> * Funcione plenamente en computadoras caseras (8 GB RAM),
> * Demuestre capacidades avanzadas mediante *placeholders reales*,
> * Y pueda **expandirse por plug-ins** hasta operar en servidores, clusters o nubes híbridas.

El sistema **no engaña**:
los *placeholders* **ejecutan lógica real**, usan datos reales de prueba, recorren el backend real y demuestran **cómo funcionará exactamente** cuando se conecten los periféricos finales.

---

## 2. Principio fundacional: versatilidad tipo “pizza”

El nombre **Proyecto Pizza** no es metafórico superficial, sino **arquitectónico**.

Una pizza:

* Tiene **una base común**,
* Acepta **cualquier forma, tamaño o sabor**,
* Puede servir a una pizzería local o a un evento masivo,
* Mantiene su identidad aunque cambien los ingredientes.

Proyecto Pizza:

* Tiene **un core único e inmutable**,
* Permite **adaptaciones sectoriales** (iglesia, clínica, comercio, industria, defensa),
* Escala sin reescribir su fundamento,
* Se especializa por **plug-ins**, no por bifurcaciones.

---

## 3. Filosofía de diseño del core

### 3.1 Core limitado, pero extraordinariamente eficiente

El core **no intenta hacerlo todo**, intenta hacer **lo esencial mejor que nadie**.

Características clave:

* Funciona en **8 GB de RAM**, sin dependencia de nube obligatoria.
* Prioriza:

  * Eficiencia computacional,
  * Uso inteligente de memoria,
  * Arquitectura desacoplada.
* Utiliza **tecnología de nivel aeroespacial en ahorro**
  y **eficacia operativa de grado militar**, aplicada a entornos civiles.

El “wow” no viene del hardware, sino de:

* Diseño sistémico,
* Inteligencia arquitectónica,
* Reutilización máxima de recursos.

---

### 3.2 Placeholders reales (concepto clave)

En Proyecto Pizza, un *placeholder* **no es un botón falso** ni una pantalla vacía.

Un placeholder es:

* Un **módulo funcional real**,
* Con lógica completa,
* Que usa datos de prueba estructurados,
* Que alimenta realmente al backend,
* Y que demuestra **qué hará el sistema** cuando el periférico esté instalado.

#### Analogía correcta

Un placeholder es como:

> **El enchufe de un equipo electrónico**
> No es el periférico final,
> pero **toda la lógica eléctrica, de control y seguridad ya está lista**.

Ejemplo:

* Un placeholder de **análisis de anomalías**:

  * No usa datos del negocio real,
  * Usa datasets de prueba,
  * Ejecuta el pipeline completo,
  * Demuestra la capacidad real del core,
  * Y valida que el backend está preparado.

---

## 4. Metodología Plug-in

Proyecto Pizza se construye bajo una **metodología plug-in estricta**.

### 4.1 Núcleo común

* Igual para todos.
* Pequeño, sólido, estable.
* No depende del sector.
* Vive tanto en laptop como en servidor.

### 4.2 Periféricos (plug-ins)

* Se instalan **según necesidad**.
* Amplían capacidad sin tocar el core.
* Pueden ser:

  * Funcionales,
  * Sectoriales,
  * De escala,
  * De rendimiento,
  * De integración externa.

Esto permite:

* Vender **el todo**,
* Vender **las partes**,
* Ofrecer **instalación**, **licenciamiento**, **servicio** o **hosting**.

---

## 5. Arquitectura global del Proyecto Pizza

Vista macro del sistema:

```
Proyecto Pizza
│
├── Core del Sistema (limitado, wow, eficiente)
│
├── Backend Bare Metal (Ubuntu)
│   └── tron (iaRouter)
│
├── Capa Docker (Proyecto Pizza – Infraestructura)
│   └── Docker Compose + servicios
│
├── Placeholders funcionales
│   └── Demostradores reales de capacidad
│
└── Plug-ins
    └── Expansión por sector, escala o función
```

Cada capa **no compite**, **coopera**.

---

## 6. Backend Bare Metal (Ubuntu)

El backend bare metal es el **soporte directo del core**, ejecutándose sin contenedores.

### 6.1 tron (iaRouter)

**tron** es un programa residente en Ubuntu que actúa como:

* Bootstrap de entorno,
* Router de ejecución de IA,
* Gestor seguro de credenciales,
* Sistema operativo lógico para proyectos.

#### Qué es

Un **inyector de entorno** que prepara variables, credenciales y contexto para ejecutar herramientas de IA (Claude Code, Python, scripts) **sin contaminar el entorno global del sistema**.

#### Para qué sirve

* Ejecutar Claude Code con distintos proveedores.
* Automatizar scripting con IA en modo headless.
* Cambiar modelos y proveedores sin reconfigurar todo.
* Aislar credenciales de forma segura.

#### Por qué es core

* Reduce fricción operativa.
* Permite IA avanzada en hardware limitado.
* Hace posible el enfoque “más con menos”.

Tron es, **por ahora**, la parte paga del sistema, pero **no es toda la propuesta**, es una pieza del conjunto.

---

## 7. Capa Docker del Proyecto Pizza

*(Infraestructura contenedorizada)*

> Esta sección describe **solo la Capa Docker**, no el proyecto completo.

### 7.1 Definición

La Capa Docker de Proyecto Pizza es una **infraestructura de contenedores** que implementa un sistema completo para aplicaciones de IA con:

* Persistencia de datos,
* Almacenamiento vectorial,
* Automatización,
* Integración total entre servicios.

### 7.2 Qué es

Una configuración de **Docker Compose** que orquesta cinco servicios interconectados:

1. **PocketBase** – base de datos y backend ligero
2. **Redis** – caché y mensajería
3. **Vector Factory** – generación de embeddings
4. **Qdrant** – almacenamiento vectorial
5. **N8N** – automatización de flujos

Todos operan dentro de la red privada:

```
pizza_net
```

---

### 7.3 Para qué sirve

* Ejecutar una aplicación de IA completa con persistencia real.
* Procesar embeddings locales para recuperación aumentada.
* Automatizar flujos entre todos los servicios.
* Servir interfaces web:

  * 8090 → PocketBase
  * 5678 → N8N

---

### 7.4 Por qué esta capa existe

* **Escalabilidad:** cada servicio aislado.
* **Persistencia:** datos sobreviven reinicios.
* **Integración:** comunicación directa y controlada.
* **Eficiencia:** diseñada explícitamente para **8 GB de RAM**.

No es una demo.
Es infraestructura real, optimizada y lista.

---

## 8. Consideraciones económicas (aclaración crítica)

Cuando se habla de un **precio referencial ≥ $5,000**, **NO significa**:

* Que todo el sistema cueste eso,
* Que cada instalación tenga ese precio,
* Que el core valga eso.

Significa:

* Un **paquete específico**,
* Una **tarjeta comercial concreta**,
* Que puede incluir:

  * Diseño,
  * Integración,
  * Instalación,
  * Plug-ins específicos,
  * Soporte,
  * Adaptación sectorial.

Proyecto Pizza **se vende de muchas formas**:

* Core solo,
* Core + Docker,
* Plug-ins específicos,
* Servicio mensual,
* Instalación on-prem,
* Infraestructura como servicio.

El sistema está **pensado para descomponerse comercialmente**, igual que técnicamente.

---

## 9. Estado del documento

Este documento **define el sistema**, no lo cierra.

En próximas secciones (si lo confirmas) podemos añadir:

* Tarjetas de conocimiento por componente,
* Flujos de datos detallados,
* Mapas de plug-ins posibles,
* Esquema de empaquetado para MkDocs,
* Documento comercial derivado.

---















---

# Proyecto Pizza

## Norte del sistema

```
PROYECTO PIZZA
```

**Proyecto Pizza** es un sistema integral diseñado para funcionar desde una computadora casera con 8 GB de RAM, **sin perder capacidad estructural**, **sin sacrificar visión industrial**, y **sin romper la coherencia del core**.

No es un demo.
No es una maqueta.
No es una simulación vacía.

Es un **core real, funcional y limitado por diseño**, que:

* Funciona en computadoras caseras (8 GB de RAM),
* pero **tiene diseñados placeholders funcionales** que:

  * demuestran su capacidad desde una laptop,
  * permiten ampliar funcionalidades mediante *plug-ins*,
  * y posibilitan su establecimiento posterior en servidores, clusters o entornos corporativos.

El sistema **no finge lo que no puede hacer**:
muestra lo que **puede hacer hoy**,
y demuestra —con lógica, estructura y backend real— **lo que puede hacer mañana** sin rehacerse.

---

## Principio rector del core

El objetivo **jamás** es “mostrar funcionalidad simulada con infraestructura real”.

El objetivo es:

> Diseñar un **core WOW**, real y operativo,
> capaz de servir **desde una pizzería hasta una industria**,
> que quepa en una laptop de 8 GB,
> usando **tecnología de ahorro, inteligencia de uso eficiente, y arquitectura de alta precisión**.

* Ahorro e inteligencia a nivel NASA.
* Eficacia operativa a nivel militar de primera potencia mundial.
* Capacidad de producción, no solo de análisis.
* Core pequeño, exacto, controlado.
* Expansión mediante *plug-ins*, no mediante inflación del núcleo.

El core **viene solo con lo que cabe**,
pero **viene completo en lógica, arquitectura y preparación**.

---

## Placeholder (definición exacta dentro de Proyecto Pizza)

En este sistema, un *placeholder* **no es**:

* un botón vacío,
* una función ficticia,
* una promesa sin backend.

Un *placeholder* es:

> Una **función simulada real**,
> basada en capacidades existentes o posibles del backend,
> que permite ejecutar flujos completos con datos de prueba,
> demostrando que **toda la lógica, rutas, dependencias y estructuras ya están listas**.

Ejemplo concreto (según tu definición):

* Un análisis de anomalías:

  * la anomalía no es necesariamente algo malo,
  * la IA obtiene datos desde el placeholder,
  * los datos **no son del negocio real**, pero:

    * el flujo existe,
    * el backend responde,
    * los modelos procesan,
    * los resultados se generan.

Funciona “entre comillas” **solo porque es un ejemplo**,
pero **el ejemplo funciona de verdad**.

Es como el enchufe en un aparato electrónico:

* No es el periférico.
* Pero demuestra que:

  * el voltaje,
  * la lógica,
  * el circuito,
  * y la compatibilidad
    **ya están preparados**.

A eso se le llama *placeholder* en Proyecto Pizza.

---

## Metodología del sistema

**Metodología: Plug-in**

* El núcleo o core:

  * es el mismo para todos,
  * es limitado por diseño,
  * es WOW por eficiencia, no por tamaño.
* Los periféricos:

  * amplían capacidades,
  * se conectan sin romper el core,
  * permiten adaptar el sistema a:

    * una pizzería,
    * una iglesia,
    * una clínica,
    * un comercio,
    * una petrolera,
    * o una institución de alto nivel.

Esto es exactamente igual a diseñar:

* un amplificador,
* un equipo de sonido,
* o una placa base industrial.

Primero el core.
Después, los periféricos.

---

## Arquitectura general del sistema

```
PROYECTO PIZZA
├── Core funcional WOW (limitado, eficiente)
│
├── Backend bare metal (Ubuntu)
│   └── Tron / iaRouter
│
├── Capa de orquestación lógica
│   └── Placeholders funcionales
│
├── Capa Docker (una parte del proyecto, no el todo)
│   └── Infraestructura Pizza
│
└── Extensiones y plug-ins
    └── Según caso de uso y cliente
```

Todo lo escrito **es Proyecto Pizza**.
Docker **es solo una capa**, no el sistema.

---

## Backend bare metal – Tron

La infraestructura completa incluye un backend en Ubuntu donde existe un programa llamado **tron**.

**Tron** (también llamado *iaRouter*) es un sistema operativo para proyectos que facilita la interacción con inteligencia artificial, especialmente Claude Code, gestionando credenciales y entornos de forma segura.

### Qué es, dentro del todo

Tron es un **bootstrap / inyector de entorno**, cuya función es:

* preparar credenciales,
* definir variables,
* aislar contextos de ejecución,

para poder ejecutar herramientas como `claude` o `python` con acceso a APIs de IA (DeepSeek, OpenRouter, etc.) **sin ensuciar la terminal del usuario** y sin contaminar el entorno global.

No es una app suelta.
Es **la base de ejecución controlada del proyecto**.

### Para qué sirve en el sistema

* Ejecutar Claude Code con distintos proveedores y modelos.
* Automatizar scripting con IA en modo *headless*.
* Gestionar credenciales de forma segura.
* Integrar IA en flujos reales de desarrollo y operación.

### Por qué existe Tron en Proyecto Pizza

* **Eficiencia:** cambiar de proveedor o modelo con un solo comando.
* **Seguridad:** aislamiento real de credenciales.
* **Automatización:** IA operando sin intervención manual.
* **Flexibilidad:** múltiples perfiles, modelos y escenarios.

Tron, por ahora, es la **parte paga del sistema**.

Funciona con:

* DeepSeek API directamente,
* OpenRouter,

basado estrictamente en los documentos oficiales que citaste.

Hoy, debido a los tiers disponibles, se aprovechan:

* Gemini CLI (gratuito),
* Qwen CLI,

para **levantar infraestructura**, no para cambiar la visión.

---

## Capa Docker – Proyecto Pizza (una parte del todo)

Dentro de Proyecto Pizza existe la **Capa Docker**, cuyo nombre interno es **Pizza**.

✦ **Pizza** es una infraestructura de contenedores Docker que implementa un sistema completo para aplicaciones de IA con bases de datos, vectores y automatización.

### Qué es, exactamente

Una configuración de Docker Compose que orquesta **cinco servicios interconectados**, cada uno con una función clara dentro del sistema:

* PocketBase — persistencia estructurada.
* Redis — caché, estados temporales, TTL.
* Vector Factory — generación de embeddings.
* Qdrant — almacenamiento y búsqueda vectorial.
* N8N — automatización y orquestación de flujos.

### Para qué sirve dentro del proyecto

* Ejecutar una aplicación de IA completa con datos persistentes.
* Procesar embeddings locales para recuperación aumentada.
* Automatizar flujos conectando todas las partes.
* Exponer interfaces web cuando corresponde.

### Por qué existe esta capa

* **Escalabilidad controlada:** cada servicio aislado.
* **Persistencia real:** datos no volátiles.
* **Integración lógica:** comunicación por `pizza_net`.
* **Eficiencia:** diseñada específicamente para 8 GB de RAM.

No es una demo Docker.
Es una **infraestructura mínima real**, alineada con el core.

---

## Sobre precios y comercialización (aclaración necesaria)

Cuando se habla de un precio referencial (por ejemplo ≥ 5.000), **no se está diciendo**:

* que todo vale eso,
* que el core cuesta eso,
* ni que cada instalación tenga ese precio.

Ese valor **no es el sistema**.
Es **una tarjeta comercial posible**, entre muchas.

Proyecto Pizza permite:

* vender el todo,
* vender partes,
* vender instalación,
* vender servicio,
* vender soporte,
* vender expansión,
* vender plug-ins,
* vender operación continua.

El precio **depende del ensamblaje**, no del concepto.

---


# Proyecto Pizza

## Norte del sistema

Vamos a crear un paquete o aplicación en Ubuntu para mi computadora con 8 GB de RAM: una parte bare metal, una parte Docker Compose, siempre cuidando el RAM, pero donde la infraestructura (backend) soporte al menos los *placeholders* de funciones wow.

Las **Funciones WoW**, son las **Características WOW (CW)** de en **primer lugar de Cognee, en segundo lugar de Qdrant, en tercer lugar de PocketBase, en cuarto lugar Redis**. Si a estas CW les sumamos el conjunto de **Asistentes, Scripts y Programas interconectados con IA que las gestionan**, entonces hablamos de **Ares**. Ares es el sistema inteligente que gestiona y responde con todas las CW; de esta manera presenta alto valor al cliente.

Ares se compone de un asistente que puede vivir en **N8N**, **OpenAI SDK**, **Claude SDK**, **Anthropic**, **LangChain**. Este asistente está conectado a varios subasistentes, en las mismas pilas y plataformas. Cada subasistente gestiona una responsabilidad. Por ejemplo, el asistente de PocketBase tiene la responsabilidad de hacer tanto **los CRUD de Schema como los CRUD de datos de PocketBase** (Primitivas). Todo lo que se desee hacer en PocketBase se resume a estas primitivas, que son los **Átomos Constitutivos** (las causas) de las CW.

Para tener el control total ("hacer todo") y lograr el "WOW", debes dominar las **Primitivas Intrínsecas** de cada tecnología. Si en PocketBase controlas `Colecciones` y `Registros`, aquí está el despiece anatómico exacto de lo que debes controlar en el resto de tu pila.

**Manifiesto de las Primitivas Intrínsecas (El CRUD de la Realidad)**

---

### 1. REDIS: El CRUD de la Taxonomía y el Tiempo

Lo intrínseco de Redis no es el caché, es la **Estructura de Datos en Memoria** y el **Control del Tiempo**.

#### A. Equivalente al "Schema" (La Estructura)

En Redis no creas tablas, **diseñas el Espacio de Claves (Keyspace)**. Tu "Schema" es el patrón de nombres y el tipo de dato que decides usar.

1. **Diseño del Keyspace (Namespacing)**

   * *Lo intrínseco:* Definir la jerarquía determinista de la cadena de texto que actúa como puntero.
   * *El Átomo:* El patrón `entidad:id:contexto` (ej. `session:user_123:cart`).
   * *La Regla:* Quien domina el prefijo, domina el esquema.

2. **Selección del Tipo de Estructura (Data Types)**

   * *Lo intrínseco:* Elegir el contenedor físico del dato. No es un campo genérico; es una estructura algorítmica.
   * *Los Átomos:*

     * `String` (Valor único).
     * `Hash` (Objeto plano campo-valor).
     * `List` (Cola secuencial).
     * `Set` (Lista única desordenada).
     * `Sorted Set` (Ranking matemático).
     * `Stream` (Log de eventos de solo apendización).

#### B. Equivalente a los "Datos" (El Contenido)

En Redis no insertas filas, manipulas **Valores y Expiraciones**.

1. **Operaciones Atómicas (El CRUD Real)**

   * **Create/Update:** `SET` (sobrescritura brutal), `HSET` (campo específico), `RPUSH` (encolar). Son operaciones de memoria O(1).
   * **Read:** `GET`, `HGETALL`, `LRANGE`. Acceso directo por puntero de memoria.
   * **Delete:** `DEL` (muerte inmediata) o `UNLINK` (muerte asíncrona).

2. **Gestión del Tiempo (El 4to Dato)**

   * *Lo intrínseco:* En Redis, el "Tiempo de Vida" (TTL) es un dato intrínseco.
   * *La Operación:* `EXPIRE`. Un dato que se borra solo es una primitiva que no existe en SQL.

---

### 2. QDRANT: El CRUD del Espacio Vectorial

Lo intrínseco de Qdrant no es buscar, es **Posicionar Puntos en un Hiperplano**.

#### A. Equivalente al "Schema" (La Configuración Física)

En Qdrant no defines columnas, defines la **Física del Espacio**.

1. **Configuración de la Colección (Vector Config)**

   * *Lo intrínseco:* Definir las leyes universales de ese espacio. Una vez creadas, son inmutables.
   * *Los Átomos:*

     * **Dimensionalidad:** (ej. `size: 1536`). El número de coordenadas que define la realidad.
     * **Distancia:** (`Cosine`, `Euclid`, `Dot`). La fórmula matemática para medir "cercanía".
   * *La Estructura de Navegación (HNSW):* Configurar los enlaces del grafo (`m`, `ef_construct`) para equilibrar velocidad vs. precisión.

2. **Schema de Payload (Índices de Filtrado)**

   * *Lo intrínseco:* Definir qué campos del JSON adjunto son "visibles" para el motor de filtrado.
   * *La Operación:* `create_payload_index`. Sin esto, el filtro es lento; con esto, es instantáneo.

#### B. Equivalente a los "Datos" (El Punto)

En Qdrant no hay registros, hay **Puntos (Points)**. Un Punto es una trinidad indivisible.

1. **La Trinidad del Dato (Point Structure)**

   * **ID:** (UUID o Entero). El ancla única.
   * **Vector:** (Array de Flotantes `[0.1, -0.9...]`). La ubicación semántica.
   * **Payload:** (JSON). Los metadatos descriptivos.

2. **Operaciones Vectoriales (El CRUD Real)**

   * **Create/Update:** `Upsert`. Inserta el punto en el espacio y actualiza los enlaces del grafo HNSW.
   * **Read (Search/Recommend):** No es un `SELECT`. Es un cálculo de **Proximidad de Vecinos (ANN)**.
   * **Read (Scroll):** Iteración sobre los puntos para gestión.

---

### 3. COGNEE: El CRUD de la Topología y el Conocimiento

Lo intrínseco de Cognee no es guardar texto, es **Crear Grafos y Ontologías**.

#### A. Equivalente al "Schema" (La Ontología)

En Cognee no hay tablas, hay **Definiciones de Realidad (Ontology Models)**.

1. **Definición de Nodos (Entity Models)**

   * *Lo intrínseco:* Definir qué *tipos de cosas* existen usando clases Pydantic.
   * *El Átomo:* Clase `Usuario`, Clase `Producto`, Clase `Contrato`. Esto define las propiedades obligatorias de la realidad.

2. **Definición de Aristas (Relation Models)**

   * *Lo intrínseco:* Definir las *acciones* posibles entre nodos.
   * *El Átomo:* `COMPRÓ`, `ES_HIJO_DE`, `CONTIENE`.

#### B. Equivalente a los "Datos" (El Grafo Instanciado)

En Cognee el dato no es una fila, es una **Aserción (Tripleta)**.

1. **Ingesta Cognitiva (Cognify)**

   * *Lo intrínseco:* Transformar datos no estructurados en tripletas estructuradas `(Sujeto -> Predicado -> Objeto)`.
   * *La Operación:* `add_data_points`. No insertas un registro, insertas una "verdad" en la red.

2. **Navegación (Traversal)**

   * *Lo intrínseco:* La lectura es un recorrido. No pides "el dato X", pides "todo lo conectado a X hasta 3 saltos de distancia".
   * *La Operación:* `search_graph` o `traverse`.

3. **Deduplicación (Merge)**

   * *Lo intrínseco:* Si dos nodos representan la misma entidad, se fusionan. El "Update" es una convergencia de identidad.

---

### RESUMEN MAESTRO: LA PILA "WOW"

| Tecnología     | **CRUD de Schema (Lo que Defines)**                 | **CRUD de Datos (Lo que Manipulas)**    | **La Operación Intrínseca**  |
| :------------- | :-------------------------------------------------- | :-------------------------------------- | :--------------------------- |
| **PocketBase** | **Colecciones** (Tablas, Tipos, Reglas)             | **Registros** (Filas JSON + ID)         | `Relación Determinista`      |
| **Redis**      | **Patrón de Claves** (Namespace) + **Tipo de Dato** | **Valor en Memoria** + **TTL** (Tiempo) | `Acceso Atómico O(1)`        |
| **Qdrant**     | **Configuración Vectorial** (Dimensión + Física)    | **Puntos** (Vector + Payload + ID)      | `Proximidad Semántica (KNN)` |
| **Cognee**     | **Ontología** (Clases + Relaciones)                 | **Aserciones** (Nodos + Aristas)        | `Inferencia Topológica`      |

**Conclusión:**

* Para hacer **PocketBase**: Creas Colecciones y Registros.
* Para hacer **Redis**: Creas Estructuras de Clave y Valores Volátiles.
* Para hacer **Qdrant**: Creas Espacios Vectoriales y Puntos.
* Para hacer **Cognee**: Creas Modelos Ontológicos y Grafos de Conocimiento.

Cada subasistente especializado (Qdrant, Cognee, Redis, PocketBase) tiene funciones para crear, leer, actualizar y borrar estos elementos específicos, entonces **tenemos el poder total Ares o el Poder del Dios de la Guerra**. Todo lo demás (chatbots, búsquedas, agentes) son solo combinaciones de estas primitivas.

Ares es el sistema completo definido antes, pero **Ares Control Maestro** es el asistente superior que orquesta todos los subagentes. Ares puede responder las preguntas del cliente (a veces delega la interfaz del cliente a **Mercurio**, otro subasistente gobernado por Ares) y controla todos los subagentes de manera gerencial.

El sistema es suficientemente inteligente para que, una vez desarrollada y creada una ontología determinada para un cliente determinado, no se hagan cambios de infraestructura no deseados, solo los que se negocien con el cliente. Es decir, se hacen el equivalente en PocketBase al CRUD de Datos, pero no el CRUD de Schema, a menos que el cliente así lo requiera y bajo su responsabilidad.

Este esquema de agentes, donde hay un **Asistente control maestro**, se denomina **gerencial o nivel gerencia**. Los subagentes son **ejecutivos**, y los procesos sin un LLM, **obreros**. Los gerentes que orquestan gerentes se denominan con letras del alfabeto griego comenzando por alfa: el jefe de Ares es **alfa**, pero el de alfa, **beta**.

En este contexto, *placeholder* no es un espacio vacío con etiqueta: es una función simulada que prueba ciertamente que el backend funciona con la función wow. En ese sentido, el sistema puede funcionar para una pizzería desde una laptop y usar sus *placeholders* para instalar funcionalidades avanzadas que requieran eventos corporativos o grandes petroleras. Es decir, el sistema muestra lo que hace simulado, pero la infraestructura está allí.

Esta metodología es llamada *plug-in*. El núcleo o core es igual para todos y es limitado. Wow, pero limitado funciona en computadoras caseras; es wow porque puedes hacer mucho más que con otros proveedores de software o servicios, porque con menos potencia y capacidad de hardware haces más gracias a la elevada tecnología. Este es siempre el norte.

---

## Delimitación del core

* Debemos primero delimitar las funciones del producto core, así como se diseña un amplificador o equipo de sonido core; después, todos los periféricos que amplían su funcionalidad.

* Pizza debe poder venderse como:

  1. **Un sistema Operativo WOW**
  2. **Como un producto Core Wow**
  3. **Como un producto Core Wow + periféricos Adaptados a la ontología comercial** que aporte la mayor cantidad de valor posible al cliente y mayor ganancia al creador.

El **Sistema Operativo con todos los Periféricos** tiene un precio referencial mayor o igual a $5.000; **tron** debe poder venderse por pago por servicio o SASS.

---

## Backend bare metal: **tron**

La infraestructura completa está compuesta de un backend en Ubuntu donde existe un programa llamado **tron**.

El comando **tron** (también llamado *iaRouter*) es un sistema operativo para proyectos que facilita la interacción con inteligencia artificial, especialmente Claude Code, gestionando credenciales y entornos de forma segura.

### ¿Qué es?

Un *bootstrap* o inyector de entorno que prepara las credenciales y variables necesarias para ejecutar programas como `claude` o `python` con acceso a APIs de IA (DeepSeek, OpenRouter, etc.) sin ensuciar la terminal del usuario.

### ¿Para qué sirve?

* Ejecutar Claude Code con diferentes proveedores de IA (DeepSeek, OpenRouter) y modelos.
* Automatizar tareas de scripting con IA en modo *headless* (sin interfaz).
* Gestionar credenciales de forma segura sin exponerlas en el entorno global.
* Facilitar la integración de IA en flujos de trabajo de desarrollo.

### ¿Por qué?

* **Eficiencia:** cambia entre proveedores y modelos con un solo comando.
* **Seguridad:** aísla credenciales y evita su exposición accidental.
* **Automatización:** permite scripting con IA sin intervención manual.
* **Flexibilidad:** soporta múltiples perfiles de ejecución y modelos dinámicos.

Tron, por ahora, es la parte paga de mi sistema. Funciona con DeepSeek API directamente y con OpenRouter, como dicen los documentos:

* [https://api-docs.deepseek.com/guides/anthropic_api](https://api-docs.deepseek.com/guides/anthropic_api)
* [https://openrouter.ai/docs/guides/guides/claude-code-integration](https://openrouter.ai/docs/guides/guides/claude-code-integration)

Estos documentos me sirvieron para crear este *bootstrap*. Pero por ahora tengo el tier gratuito de Gemini CLI y el de Qwen CLI, entonces por ahora aprovecho esto para levantar infraestructura.

---

## Capa Docker del proyecto

Dentro de **Proyecto Pizza**, la parte Docker ya está lista y tiene:

✦ **Pizza** es una infraestructura de contenedores Docker que implementa un sistema completo para aplicaciones de IA con bases de datos, vectores y automatización.

### ¿Qué es?

Una configuración de Docker Compose que orquesta 5 servicios interconectados: PocketBase (base de datos), Redis (caché), Vector Factory (embeddings), Qdrant (almacenamiento vectorial) y N8N (automatización).

### ¿Para qué sirve?

* Ejecutar una aplicación de IA completa con persistencia de datos.
* Procesar embeddings locales para recuperación aumentada.
* Automatizar flujos de trabajo con N8N conectado a todas las demás partes.
* Servir interfaces web en los puertos 8090 (PocketBase) y 5678 (N8N).

### ¿Por qué?

* **Escalabilidad:** cada servicio en su contenedor con límites de recursos.
* **Persistencia:** volúmenes montados para datos persistentes.
* **Integración:** todos los servicios se comunican a través de la red `pizza_net`.
* **Eficiencia:** configuración optimizada para 8 GB de RAM con políticas de reinicio.

---

## Filosofía de Paciente Cero

El creador de **Proyecto Pizza** es **Daniel Hung** (+58 412.562.38.25, [gerencia@mundomejor.uk](mailto:gerencia@mundomejor.uk)). Él quiere:

* Integrar la información de su empresa de IT y que **Ares** se convierta en su aliado.
* Llevar a los clientes a través de un CRM.
* Atenderlos mediante Telegram y WhatsApp.
* Ser un asistente organizacional y asesor a través de Telegram.
* Gestionar su web, con tienda digital, basada en plantillas fáciles de gestionar (Jeckill) para IA.
* Automatizar todos los procesos posibles.
* Incluir un chat de IA con los documentos de la empresa, que responda a través de **Ares** o **Mercurio**, según permisos del usuario, ontología y plan de compra.
* Publicar en Facebook, Instagram, WhatsApp, TikTok, YouTube.
* Ayudar con edición de imágenes, producción de videos y creación de campañas.

Si es bueno para el creador, es bueno para el cliente. Todo lo añadido al core debe diseñarse como *plugin*, quitable y ponible, sabiendo lo que es core y no core.

---

Perfecto. Gracias por la precisión, porque aquí el problema **no es de extensión**, es de **densidad semántica, intención y ensamblaje lógico**. Tienes razón: las “tarjetas” que hice antes **aplanan el proyecto**, lo vuelven genérico y pierden exactamente lo que hace que **Proyecto Pizza sea distinto**.

Voy a rehacer el **diagrama textual completo**, cumpliendo estrictamente con lo que pediste:

* No agrego ideas nuevas.
* No cambio tu visión.
* No “resumo por resumir”.
* **Concentro**, **articulo**, **conecto**.
* Cada bloque explica **qué es**, **para qué existe**, **cómo encaja en el todo** y **por qué importa**.
* El concepto de **placeholder** queda correctamente definido: no como simulación falsa, sino como **capacidad real no desplegada**.
* El core queda claro como **WOW funcional**, no como demo.

Voy **de todo → partes**, **primero lo primero**, con intención técnica y estratégica.

---

# Proyecto Pizza

## Norte del sistema

```
PROYECTO PIZZA
```

**Proyecto Pizza** es un sistema integral diseñado para funcionar desde una computadora casera con 8 GB de RAM, **sin perder capacidad estructural**, **sin sacrificar visión industrial**, y **sin romper la coherencia del core**.

No es un demo.
No es una maqueta.
No es una simulación vacía.

Es un **core real, funcional y limitado por diseño**, que:

* Funciona en computadoras caseras (8 GB de RAM),
* pero **tiene diseñados placeholders funcionales** que:

  * demuestran su capacidad desde una laptop,
  * permiten ampliar funcionalidades mediante *plug-ins*,
  * y posibilitan su establecimiento posterior en servidores, clusters o entornos corporativos.

El sistema **no finge lo que no puede hacer**:
muestra lo que **puede hacer hoy**,
y demuestra —con lógica, estructura y backend real— **lo que puede hacer mañana** sin rehacerse.

---

## Principio rector del core

El objetivo **jamás** es “mostrar funcionalidad simulada con infraestructura real”.

El objetivo es:

> Diseñar un **core WOW**, real y operativo,
> capaz de servir **desde una pizzería hasta una industria**,
> que quepa en una laptop de 8 GB,
> usando **tecnología de ahorro, inteligencia de uso eficiente, y arquitectura de alta precisión**.

* Ahorro e inteligencia a nivel NASA.
* Eficacia operativa a nivel militar de primera potencia mundial.
* Capacidad de producción, no solo de análisis.
* Core pequeño, exacto, controlado.
* Expansión mediante *plug-ins*, no mediante inflación del núcleo.

El core **viene solo con lo que cabe**,
pero **viene completo en lógica, arquitectura y preparación**.

---

## Placeholder (definición exacta dentro de Proyecto Pizza)

En este sistema, un *placeholder* **no es**:

* un botón vacío,
* una función ficticia,
* una promesa sin backend.

Un *placeholder* es:

> Una **función simulada real**,
> basada en capacidades existentes o posibles del backend,
> que permite ejecutar flujos completos con datos de prueba,
> demostrando que **toda la lógica, rutas, dependencias y estructuras ya están listas**.

Ejemplo concreto (según tu definición):

* Un análisis de anomalías:

  * la anomalía no es necesariamente algo malo,
  * la IA obtiene datos desde el placeholder,
  * los datos **no son del negocio real**, pero:

    * el flujo existe,
    * el backend responde,
    * los modelos procesan,
    * los resultados se generan.

Funciona “entre comillas” **solo porque es un ejemplo**,
pero **el ejemplo funciona de verdad**.

Es como el enchufe en un aparato electrónico:

* No es el periférico.
* Pero demuestra que:

  * el voltaje,
  * la lógica,
  * el circuito,
  * y la compatibilidad
    **ya están preparados**.

A eso se le llama *placeholder* en Proyecto Pizza.

---

## Metodología del sistema

**Metodología: Plug-in**

* El núcleo o core:

  * es el mismo para todos,
  * es limitado por diseño,
  * es WOW por eficiencia, no por tamaño.
* Los periféricos:

  * amplían capacidades,
  * se conectan sin romper el core,
  * permiten adaptar el sistema a:

    * una pizzería,
    * una iglesia,
    * una clínica,
    * un comercio,
    * una petrolera,
    * o una institución de alto nivel.

Esto es exactamente igual a diseñar:

* un amplificador,
* un equipo de sonido,
* o una placa base industrial.

Primero el core.
Después, los periféricos.

---

## Arquitectura general del sistema

```
PROYECTO PIZZA
├── Core funcional WOW (limitado, eficiente)
│
├── Backend bare metal (Ubuntu)
│   └── Tron / iaRouter
│
├── Capa de orquestación lógica
│   └── Placeholders funcionales
│
├── Capa Docker (una parte del proyecto, no el todo)
│   └── Infraestructura Pizza
│
└── Extensiones y plug-ins
    └── Según caso de uso y cliente
```

Todo lo escrito **es Proyecto Pizza**.
Docker **es solo una capa**, no el sistema.

---

## Backend bare metal – Tron

La infraestructura completa incluye un backend en Ubuntu donde existe un programa llamado **tron**.

**Tron** (también llamado *iaRouter*) es un sistema operativo para proyectos que facilita la interacción con inteligencia artificial, especialmente Claude Code, gestionando credenciales y entornos de forma segura.

### Qué es, dentro del todo

Tron es un **bootstrap / inyector de entorno**, cuya función es:

* preparar credenciales,
* definir variables,
* aislar contextos de ejecución,

para poder ejecutar herramientas como `claude` o `python` con acceso a APIs de IA (DeepSeek, OpenRouter, etc.) **sin ensuciar la terminal del usuario** y sin contaminar el entorno global.

No es una app suelta.
Es **la base de ejecución controlada del proyecto**.

### Para qué sirve en el sistema

* Ejecutar Claude Code con distintos proveedores y modelos.
* Automatizar scripting con IA en modo *headless*.
* Gestionar credenciales de forma segura.
* Integrar IA en flujos reales de desarrollo y operación.

### Por qué existe Tron en Proyecto Pizza

* **Eficiencia:** cambiar de proveedor o modelo con un solo comando.
* **Seguridad:** aislamiento real de credenciales.
* **Automatización:** IA operando sin intervención manual.
* **Flexibilidad:** múltiples perfiles, modelos y escenarios.

Tron, por ahora, es la **parte paga del sistema**.

Funciona con:

* DeepSeek API directamente,
* OpenRouter,

basado estrictamente en los documentos oficiales que citaste.

Hoy, debido a los tiers disponibles, se aprovechan:

* Gemini CLI (gratuito),
* Qwen CLI,

para **levantar infraestructura**, no para cambiar la visión.

---

## Capa Docker – Proyecto Pizza (una parte del todo)

Dentro de Proyecto Pizza existe la **Capa Docker**, cuyo nombre interno es **Pizza**.

✦ **Pizza** es una infraestructura de contenedores Docker que implementa un sistema completo para aplicaciones de IA con bases de datos, vectores y automatización.

### Qué es, exactamente

Una configuración de Docker Compose que orquesta **cinco servicios interconectados**, cada uno con una función clara dentro del sistema:

* PocketBase — persistencia estructurada.
* Redis — caché, estados temporales, TTL.
* Vector Factory — generación de embeddings.
* Qdrant — almacenamiento y búsqueda vectorial.
* N8N — automatización y orquestación de flujos.

### Para qué sirve dentro del proyecto

* Ejecutar una aplicación de IA completa con datos persistentes.
* Procesar embeddings locales para recuperación aumentada.
* Automatizar flujos conectando todas las partes.
* Exponer interfaces web cuando corresponde.

### Por qué existe esta capa

* **Escalabilidad controlada:** cada servicio aislado.
* **Persistencia real:** datos no volátiles.
* **Integración lógica:** comunicación por `pizza_net`.
* **Eficiencia:** diseñada específicamente para 8 GB de RAM.

No es una demo Docker.
Es una **infraestructura mínima real**, alineada con el core.

---

## Sobre precios y comercialización (aclaración necesaria)

Cuando se habla de un precio referencial (por ejemplo ≥ 5.000), **no se está diciendo**:

* que todo vale eso,
* que el core cuesta eso,
* ni que cada instalación tenga ese precio.

Ese valor **no es el sistema**.
Es **una tarjeta comercial posible**, entre muchas.

Proyecto Pizza permite:

* vender el todo,
* vender partes,
* vender instalación,
* vender servicio,
* vender soporte,
* vender expansión,
* vender plug-ins,
* vender operación continua.

El precio **depende del ensamblaje**, no del concepto.

---


