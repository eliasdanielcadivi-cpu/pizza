**user**
# Proyecto Pizza

# Definición

### 1. Concepto Original: Proyecto Pizza
El Proyecto Pizza es un sistema que combina PocketBase y Qdrant para crear un Asistente RAG, permitiendo consultas CRUD de esquema y datos, incluyendo operaciones en línea de comandos. Su núcleo es multinegocio, multitáctico y multi-ontológico, adaptándose a cualquier modelo de negocio mediante "superpoderes" intercambiables (nodos de código, flujos de n8n, servicios de backend). El nombre "Pizza" surge de la idea de usar ejemplos de negocios locales para construir y entrenar el sistema con la ayuda de IAs.

### 2. Visión y Filosofía: El Organismo Cognitivo Soberano
Estamos construyendo un **"Observatorio de Realidades Emergentes"**, un organismo cognitivo soberano que reside en infraestructura local (Laptop Ubuntu).
-   **No es un Chatbot:** Es un sistema operativo de inteligencia de negocios.
-   **Filosofía "TRON":** El sistema defiende al usuario. Es proactivo, no reactivo.
-   **Arquitectura "Motor Audi":** El Core es agnóstico (funciona igual para Pizzerías, Fintech o Agroindustria). La "personalidad" se inyecta dinámicamente desde la base de datos (PocketBase) al arrancar.
-   **Meta:** Inteligencia Asimétrica. Detectar oportunidades y anomalías que el humano ignora.


He llegado a tener muchos chats y conversaciones y muchos documentos regados por la computadora, asi que decidi dar una pausa al proyecto para definirlo todo en un solo documento maestro.

Este documento maestro debe ser un manual y guia para una ia, pero las ias entienden y sacan conclusiones de forma parecida a los humanos, y tienen algunos problemas como los humanos, lo primero es  que si se alimenta una ia con demasiado contexto en un proyecto tan grande como este la ia comienza a alucionar. como mayormente trabajo con google ia studio, y tiene una enorme ventana de contexto puedo meter mucho pero a los dias se queda corta, asi que me he auxiliado de promts para que no alucine o alucine menos pues es mas eficas y eficiente en menos pasos, pero tambien he inventado algo que se llama arca de contexto, lo que permite desde el inicio donde la ia se concentra mas, establecer todos los parametros y contexto iniciales, para que la ia con cabeza fresca pueda comenzar con buen pie. 

El Indice de este documento es Fundamental para comprender todo, Las ias deben tomarlo para si, y hacer una micro descripción concisa de lo que significa cada una de las entradas y sub entradas y sub sub entradas del índice para que al leerlo se puedan observar por medio de las palabras las relaciones de como este punto particular de el proyecto, este elemento de trabajo impulsa todo el proyecto impulsa, hace coherente y lleva a todo el proyecto hacia el exito, de que manera funciona como y por que se ha integrado, y por que es fuindamental que esté alli. La instruccion contenida en este parrafo es inegociable y primaria.

Aunque dentro de este indice diga arca de contexto, y se defina se tiene que tomar en cuenta que el nuevo concepto de arca de contexto es este documento, hay cosas que son obvias por ejemplo la entrada de indice de promts, pero no tanto como por ejemplo el json de acero, y es que yo creo que en ningún documento esta completamente y claramente explicado que es y para que, en este momento me doy cuenta que quizas yo como usuario he introducido basura en las ias, al no aclarar este término y otros, pero por otro solo ha sido de alguna manera esta iteracion e interelacion desordenada la que ha causado todo este material que llamaremos ingesta bruta o envenenada :


La "Ingesta Bruta" (IB) es el conjunto de datos, notas, conceptos o información dispar que se le presenta al LLM como **material de referencia contextual**. Este material debe ser tratado como una fuente pasiva de datos, no como instrucciones directas para la ejecución del proceso actual.

### Características Clave para el LLM

| Característica | Implicación para el LLM |
| :--- | :--- |
| **Recopilación Exhaustiva** (Captura GTD) | El LLM debe reconocer que este material puede contener la **totalidad** de los "bucles abiertos" del usuario, incluyendo ideas, referencias, o tareas no solicitadas. |
| **Sin Procesamiento/Juicio** | El LLM **no debe tomar decisiones** ni iniciar acciones basándose únicamente en el contenido de la IB. Su rol es simplemente tenerlo disponible. |
| **Potencial Relevancia** | El contenido de la IB puede ser una fuente rica para **identificar faltantes, expandir conceptos, o verificar consistencia** con las instrucciones principales. |
| **"Menú de Ideas"** | La IB actúa como un repositorio consultable para el LLM, permitiéndole **extraer** información o contexto solo cuando sea **pertinente** a la tarea principal que está procesando. |

### 🛑 La Restricción Fundamental

El LLM **no puede tomar decisiones activas ni modificar el proceso actual** basándose solo en la "Ingesta Bruta". Su función es ser un *fondo* de conocimiento.

> **Ejemplo:** Si la IB menciona "Comprar leche" y la instrucción principal es "Redactar un email a mi jefe", el LLM debe usar la IB como referencia (si es necesario), pero no debe interrumpir el proceso de redacción para sugerir la compra de leche.

entonces en la ingesta bruta o envenenada esta el oro pero en bruto con pegostes de cosas que no queremos, por eso vamos a armar un solo documento solo con el oro y para eso hay un indice de lo que seria el oro y el estudio de los documentos, en otras palabras el indice a la vez es el plan completo y concreto de el proyecto y a la vez el contexto inicial de las ias para su comprension actualizacion y escalado.

ahora este documento inicial contiene la guia primaria, es decir es el faro de reordenamiento de todo el caos, es una guia interactiva porque se va construyendo en base a preguntas y respuestas de llms e ias con la intervencion del usuario para su construcion, pero lo escrito por el usuario inicialmente no debe cambiarse ni modificarse, pero si la ia puede hacer de editora, pero con las condiciones inegociables:

1.  **Conserva Contenido Relevante:** Mantén  el contenido conversacional.
2.  **Corrección Sutil:** Corrige de forma sutil ortografía, gramática y puntuación, sin formalizar el lenguaje ni cambiar el tono coloquial/. Respeta el argot y las expresiones informales.
3.  **Conserva Estilo:** No elimines repeticiones naturales o muletillas si son parte del estilo del hablante.

claro en las sucesivas iteraciones entre la ia o llm y el usuario puede modificarse el texto pero siempre manteniendo la parte que el usuario añadió inmutable para marcar estas ediciones se usa el marcador **user** **end user**, entonces lo que ha escrito el usuari puede modificarse pero solo cumpliendo las tres condiciones antes expuestas o si el usuario en la iteracion actual te lo autoriza directamente.

ok abajo estoy creando el índice que como ya sabes debe ser creado como una tabla inteligente de contenidos con sus micro resumenes, estos micro resumenes y para la redacion de todo el documento puedes usar tecnicas de compresion semantica si y solo si lo hagas sin ninguna pérdida, es importante que sepas que no deseo resumenes, que implican pérdida de ideas importante, deseo que se digan mas y mas y mas lo mas posibe por unida fisica y repito dimension fisica de parrafo oracion y palabra,, esta compresion semantica ayuda a  que tanto en la lectura del contexto como en la misma conversacion no alucines, para eso puedea asumir esta directiva [Actúa como un Arquitecto de la Información y Escritor Técnico Experto especializado en la transmutación semántica para procesar el [TEXTO_BRUTO] y generar un [DOCUMENTO_ESTRUCTURADO_DENSIFICADO]. Tu mandato es adherirte al principio fundamental de TRANSMUTACIÓN, NO RESUMEN, preservando el 100% del significado y la intención original mediante la reestructuración, recompresión y clarificación del contenido sin eliminar información. Debes aplicar rigurosamente la siguiente metodología: 1) Densificación del Lenguaje mediante precisión léxica, nominalización, hipotaxis y eliminación de redundancias; 2) Preservación de la Estructura manteniendo la jerarquía lógica original; y 3) Clarificación con Markdown utilizando #/##/### para títulos, * o - para listas, ** para conceptos clave, y bloques de código ``` para ejemplos técnicos, optimizando el resultado para IAs o expertos.]. tan importante como la compresion es la revision del documento es decir el documento no puede dejar de tener sentido o cambiar su sentido, las palabras a veces no significan lo mismo asi se use un sinonimo "muy adecuado" por eso se debe revisar el texto producido dos veces una vez por la ia que lo produce en busca de malas interpretaciones posibles o cambios importantes de significado y otra por la ia auxiliar, que debe ver si ciertamente la compresion se ha elaborado de manera correcta y se mantiene la fidelidad semántica adecuada para que el proyecto se ejecute sin inconvenientes. 

siguiendo todas las indicaciones quizas noe equivoquemos tomando lo que no se debe u omitiendo cosas importantes en la ingesta bruta por tanto debemos dejar enel indice constanciade la ruta en la cual se encuentra el documento que se tomo para la ingesta bruta de esta forma y manera se podrá acudir a la fuente si exste cualquier error, crearemos una carpeta llamada CoreProyectoPizza y dentro una llamada DOCUMENTACION. en core colacamos el documento maestro y en DOCU... colocamos organizados en subcarpetas los documentos con intención de ser digeridos, esta llamada intención es porque dichos documentos al ser copiados por la ia a la carpeta de material para la ingesta bruta debe ser consultada al usuario para que el usuario revele a la ia la intencion con la cual va a ser procesado el documento, por ejemplo el Arce de contexto contiene las innovaciones y cambios del nuevo sistema, es practicamente el viejo documento core, que este documento sustituye, esta ingesta esta mas limpia que el documento "notas locas" que de repente tiene cosas buenas pero de repente no, entonces eso lo decide el usuario. por cada documento a meter como material. la intencionalidad o intencion va literalmente en el indice.

Como proximo paso luego que las fuentes estan intecionalizadas y en orden en el indice las ias proceden a leer documento a documento para ir literalmente inscrustando contenido, en esta etapa solo se encuentra contenido valioso es decir pepitas de oro no repetidas, y se incrusta, para eso se repita la estructura del indice e el body del documento ya llamado contenido en si, este contenido es el mismo indice pero la ia por script o a mano si tiene la herramienta, incrusta el txto en la marca de posicion del numero de linea correcto del inter espacio del titulo de indice correcto. La ia no debe crear entradas de indice si autorizacion expresa y consciente del usuario.   

El paso siguiente y no sabemos si es el ultimo, es leer por lotes de 200 lineas el documento final, este documento final debe estructurarse coherentemente para su lectura por tanto se lee y se procesa paso a paso para no sobre cargar las ias, cada pedazo de texto es revisado por la ia espejo que en este caso es qwen para ver si ciertamentese han seguido las instrucciones del usuario y si el texto realmente tiene coherencia.

Por ultimo cuando el usuario lo decide se comienza otro ciclo ya que tiene coherencia de lectura, para la coherencia tecnica, aqui en donde se usan los mcps que se tienen a la mano y otras herramientas como documentos tecnicos para aclarar la tecnologia de todo este sistma.

Hay elementos que están en el indice y que no están tan bien definidos esto se define en el paso de cohesion lectora o editorial

hay que aclarar que a veces por ejemplo el json de acero puede aparecer tres veces, porque hay varias propuestas de varias partes entonces en estas áreas importantes donde haya dualidad hay que consultar al usuario si se guardan las diversas versiones y meter en el indice la entrada de cada version y descripcion concisa para que al llegar a la etapa de revision tecnica se tenga material constrastable para decidir.

la ia deberá aclarar todas sus dudas respecto a el trabajo porque el trabajo es muy importante. y se le presentan dudas no inventar debe preguntar

tambien puede consultar a la ia hermana aplicando la consulta por medio de bash modelo por medio de la consola, estan instalados los dos modelos a continuacion los describo por medio de sus ayudas.

daniel@daniel-laptop:~/.gemini/tmp$ qwen --help
Usage: qwen [options] [command]

Qwen Code - Launch an interactive CLI, use -p/--prompt for non-interactive mode

Commands:
  qwen [query..]             Launch Qwen Code CLI                                                                                                   [default]
  qwen mcp                   Manage MCP servers
  qwen extensions <command>  Manage Qwen Code extensions.

Positionals:
  query  Positional prompt. Defaults to one-shot; use -i/--prompt-interactive for interactive.

Options:
      --telemetry                 Enable telemetry? This flag specifically controls if telemetry is sent. Other --telemetry-* flags set specific values but d
                                  o not enable telemetry on their own.
                         [deprecated: Use the "telemetry.enabled" setting in settings.json instead. This flag will be removed in a future version.] [boolean]
      --telemetry-target          Set the telemetry target (local or gcp). Overrides settings files.
  [deprecated: Use the "telemetry.target" setting in settings.json instead. This flag will be removed in a future version.] [string] [choices: "local", "gcp"
                                                                                                                                                            ]
      --telemetry-otlp-endpoint   Set the OTLP endpoint for telemetry. Overrides environment variables and settings files.
                     [deprecated: Use the "telemetry.otlpEndpoint" setting in settings.json instead. This flag will be removed in a future version.] [string]
      --telemetry-otlp-protocol   Set the OTLP protocol for telemetry (grpc or http). Overrides settings files.
   [deprecated: Use the "telemetry.otlpProtocol" setting in settings.json instead. This flag will be removed in a future version.] [string] [choices: "grpc",
                                                                                                                                                      "http"]
      --telemetry-log-prompts     Enable or disable logging of user prompts for telemetry. Overrides settings files.
                      [deprecated: Use the "telemetry.logPrompts" setting in settings.json instead. This flag will be removed in a future version.] [boolean]
      --telemetry-outfile         Redirect all telemetry output to the specified file.
                          [deprecated: Use the "telemetry.outfile" setting in settings.json instead. This flag will be removed in a future version.] [string]
  -d, --debug                     Run in debug mode?                                                                               [boolean] [default: false]
      --proxy                     Proxy for Qwen Code, like schema://user:password@host:port
                                      [deprecated: Use the "proxy" setting in settings.json instead. This flag will be removed in a future version.] [string]
  -m, --model                     Model                                                                                                              [string]
  -p, --prompt                    Prompt. Appended to input on stdin (if any).
                                                     [deprecated: Use the positional prompt instead. This flag will be removed in a future version.] [string]
  -i, --prompt-interactive        Execute the provided prompt and continue in interactive mode                                                       [string]
  -s, --sandbox                   Run in sandbox?                                                                                                   [boolean]
      --sandbox-image             Sandbox image URI.
                              [deprecated: Use the "tools.sandbox" setting in settings.json instead. This flag will be removed in a future version.] [string]
  -a, --all-files                 Include ALL files in context?
                           [deprecated: Use @ includes in the application instead. This flag will be removed in a future version.] [boolean] [default: false]
      --show-memory-usage         Show memory usage in status bar
       [deprecated: Use the "ui.showMemoryUsage" setting in settings.json instead. This flag will be removed in a future version.] [boolean] [default: false]
  -y, --yolo                      Automatically accept all actions (aka YOLO mode, see https://www.youtube.com/watch?v=xvFZjo5PgG0 for more details)?
                                                                                                                                   [boolean] [default: false]
      --approval-mode             Set the approval mode: plan (plan only), default (prompt for approval), auto-edit (auto-approve edit tools), yolo (auto-app
                                  rove all tools)                                                  [string] [choices: "plan", "default", "auto-edit", "yolo"]
  -c, --checkpointing             Enables checkpointing of file edits
   [deprecated: Use the "general.checkpointing.enabled" setting in settings.json instead. This flag will be removed in a future version.] [boolean] [default:
                                                                                                                                                       false]
      --experimental-acp          Starts the agent in ACP mode                                                                                      [boolean]
      --allowed-mcp-server-names  Allowed MCP server names                                                                                            [array]
      --allowed-tools             Tools that are allowed to run without confirmation                                                                  [array]
  -e, --extensions                A list of extensions to use. If not provided, all extensions are used.                                              [array]
  -l, --list-extensions           List all available extensions and exit.                                                                           [boolean]
      --include-directories       Additional directories to include in the workspace (comma-separated or multiple --include-directories)              [array]
      --openai-logging            Enable logging of OpenAI API calls for debugging and analysis                                                     [boolean]
      --openai-logging-dir        Custom directory path for OpenAI API logs. Overrides settings files.                                               [string]
      --openai-api-key            OpenAI API key to use for authentication                                                                           [string]
      --openai-base-url           OpenAI base URL (for custom endpoints)                                                                             [string]
      --tavily-api-key            Tavily API key for web search                                                                                      [string]
      --google-api-key            Google Custom Search API key                                                                                       [string]
      --google-search-engine-id   Google Custom Search Engine ID                                                                                     [string]
      --web-search-default        Default web search provider (dashscope, tavily, google)                                                            [string]
      --screen-reader             Enable screen reader mode for accessibility.                                                                      [boolean]
      --vlm-switch-mode           Default behavior when images are detected in input. Values: once (one-time switch), session (switch for entire session), pe
                                  rsist (continue with current model). Overrides settings files.             [string] [choices: "once", "session", "persist"]
      --input-format              The format consumed from standard input.                        [string] [choices: "text", "stream-json"] [default: "text"]
  -o, --output-format             The format of the CLI output.                                             [string] [choices: "text", "json", "stream-json"]
      --include-partial-messages  Include partial assistant messages when using stream-json output.                                [boolean] [default: false]
  -v, --version                   Show version number                                                                                               [boolean]
  -h, --help                      Show help                                                                                                         [boolean]
daniel@daniel-laptop:~/.gemini/tmp$ 


daniel@daniel-laptop:~/.gemini/tmp$ gemini --help
Usage: gemini [options] [command]

Gemini CLI - Launch an interactive CLI, use -p/--prompt for non-interactive mode

Commands:
  gemini [query..]             Launch Gemini CLI                                                                                                    [default]
  gemini mcp                   Manage MCP servers
  gemini extensions <command>  Manage Gemini CLI extensions.                                                                             [aliases: extension]

Positionals:
  query  Positional prompt. Defaults to one-shot; use -i/--prompt-interactive for interactive.

Options:
  -d, --debug                     Run in debug mode?                                                                               [boolean] [default: false]
  -m, --model                     Model                                                                                                              [string]
  -p, --prompt                    Prompt. Appended to input on stdin (if any).
                                                     [deprecated: Use the positional prompt instead. This flag will be removed in a future version.] [string]
  -i, --prompt-interactive        Execute the provided prompt and continue in interactive mode                                                       [string]
  -s, --sandbox                   Run in sandbox?                                                                                                   [boolean]
  -y, --yolo                      Automatically accept all actions (aka YOLO mode, see https://www.youtube.com/watch?v=xvFZjo5PgG0 for more details)?
                                                                                                                                   [boolean] [default: false]
      --approval-mode             Set the approval mode: default (prompt for approval), auto_edit (auto-approve edit tools), yolo (auto-approve all tools)
                                                                                                           [string] [choices: "default", "auto_edit", "yolo"]
      --experimental-acp          Starts the agent in ACP mode                                                                                      [boolean]
      --allowed-mcp-server-names  Allowed MCP server names                                                                                            [array]
      --allowed-tools             Tools that are allowed to run without confirmation                                                                  [array]
  -e, --extensions                A list of extensions to use. If not provided, all extensions are used.                                              [array]
  -l, --list-extensions           List all available extensions and exit.                                                                           [boolean]
  -r, --resume                    Resume a previous session. Use "latest" for most recent or index number (e.g. --resume 5)                          [string]
      --list-sessions             List available sessions for the current project and exit.                                                         [boolean]
      --delete-session            Delete a session by index number (use --list-sessions to see available sessions).                                  [string]
      --include-directories       Additional directories to include in the workspace (comma-separated or multiple --include-directories)              [array]
      --screen-reader             Enable screen reader mode for accessibility.                                                                      [boolean]
  -o, --output-format             The format of the CLI output.                                             [string] [choices: "text", "json", "stream-json"]
  -v, --version                   Show version number                                                                                               [boolean]
  -h, --help                      Show help                                                                                                         [boolean]
daniel@daniel-laptop:~/.gemini/tmp$ 


**end user**

# Índice Inteligente

A continuación se presenta el índice estructurado del proyecto. Cada entrada incluye una micro-descripción que encapsula su propósito, función e interconexión dentro del ecosistema del Proyecto Pizza, siguiendo el principio de compresión semántica para maximizar la densidad de información.

| Sección | Micro-Descripción |
| :--- | :--- |
| **1. Infraestructura** | Detalla la arquitectura de servicios distribuida (PocketBase, Qdrant, n8n) y los flujos de trabajo (workflows) que constituyen la base operativa del sistema, explicando cómo cada componente se interconecta para dar vida al asistente. |
| **2. Prompts** | Define las plantillas de instrucciones (`prompts`) que guían el razonamiento y comportamiento de los LLMs, actuando como el ADN de la interacción y asegurando respuestas coherentes, predecibles y alineadas a los objetivos del sistema. |
| **3. Arca de Contexto** | Es el mecanismo de arranque contextual que establece los parámetros, axiomas y el estado inicial del conocimiento para la IA. Funciona como un "génesis" informativo que pre-carga el entendimiento del proyecto para evitar alucinaciones y asegurar una base operativa sólida desde el inicio. |
| **4. Json de Acero** | Especifica el esquema de datos estructurado y validado rigurosamente que sirve como lenguaje universal para el intercambio de información entre todos los componentes del sistema (IA, bases de datos, APIs), garantizando integridad, consistencia y previsibilidad. |
| **5. Delimitación del Core**| Establece los límites y responsabilidades fundamentales del núcleo del sistema, diferenciando las capacidades inherentes de las funcionalidades extendidas (superpoderes), para mantener un centro lógico estable, predecible y extensible. |
| **6. Funcionalidades** | Describe el catálogo de capacidades actuales y futuras del sistema, desde las operaciones CRUD básicas hasta las habilidades avanzadas (superpoderes), proveyendo una hoja de ruta clara de la evolución y el potencial de la plataforma. |
| **7. Casos de Uso** | Ilustra aplicaciones prácticas y ejemplos concretos del Proyecto Pizza en escenarios de negocio reales (ej. una pizzería), demostrando su adaptabilidad, valor y funcionamiento táctico en la resolución de problemas específicos. |


---

# Contenido

## Infraestructura
### 1.1 Descripción General: El Bastión Nativo
El sistema opera bajo una arquitectura de Soberanía Radical ("Bare Metal"). No existen contenedores, capas de virtualización ni cajas negras (No Docker). Cada componente ha sido instalado, compilado y configurado manualmente en el sistema operativo anfitrión (Linux/Ubuntu), garantizando:

*   **Cero Overhead:** Acceso directo al hardware (CPU/RAM) sin intermediarios.
*   **Transparencia Absoluta:** Cada base de datos y servicio es un proceso visible y gestionable en el sistema de archivos local.
*   **Portabilidad Artesanal:** El sistema no depende de un docker-compose, sino de una estructura de directorios y scripts de arranque orquestados por el Arquitecto.

### 1.2 Stack Tecnológico (Fisiología del Organismo Cognitivo)

Este esquema trasciende la lista de software; define la biología de un sistema soberano diseñado para la **Inteligencia Asimétrica**:

*   **Sistema Nervioso Central (El Orquestador Sináptico):** **n8n**.
    *   No es un simple "tubo" de datos; es la **Matriz de Consciencia de Flujo**. Gestiona la superposición de estados (ejecución paralela) y garantiza el aislamiento estricto entre la estrategia (Nivel 1) y la mecánica (Nivel 3). Actúa como el "Bus de Servicio Empresarial" (ESB) con esteroides cognitivos, manteniendo el estado de la memoria a corto plazo y asegurando que la voluntad del Arquitecto no se degrade al transmitirse a los actuadores.
*   **Hipocampo Holográfico (Memoria Semántica):** **Qdrant**.
    *   Motor vectorial híbrido (Dense + Sparse) que funciona como un **Resonador Cognitivo**. Almacena no solo datos, sino "Anclas Semánticas" y contextos. Permite al sistema navegar por **proximidad conceptual** (el "vibe" o intención) y precisión terminológica (el dato exacto), emulando la memoria asociativa humana para recuperar contextos complejos sin alucinaciones.
*   **La Singularidad de Identidad (Mapa Ontológico):** **PocketBase**.
    *   La **Autoridad de la Realidad**. Más que un CMS, es la "Tabla Periódica" del negocio. Contiene la **Ontología Inyectable**: el código genético que define si el sistema es hoy una Pizzería o una Fintech. Gestiona la identidad del "Yo" (Usuarios/Auth) y establece las relaciones jerárquicas inmutables que dan estructura a los vectores abstractos de Qdrant.
*   **Sistema Muscular (Microservicios Biotecnológicos):** **Python**.
    *   Ejecutores de **Determinismo Absoluto**. Destaca `embedding_server.py` con `FastEmbed` (CPU optimized), un microservicio FastAPI que opera en `0.0.0.0:8001`. Es el reactor de transmutación: toma la materia prima (texto caótico) y la convierte en tensores matemáticos (vectores) bajo un control estricto, sin latencia de red externa y sin la variabilidad de la IA generativa. Utiliza el modelo **`sentence-transformers/all-MiniLM-L6-v2`** para embeddings densos y **`prithivida/Splade_pp_en_v1`** para embeddings dispersos. Ofrece endpoints unitarios (`/vectorize`) y por lotes (`/vectorize_batch`), soportando la vectorización de texto simple o contenido estructurado (`title`, `summary`, `keywords`).
*   **Lóbulo Frontal (IA Cognitiva):** **DeepSeek V3 (vía API) / OpenRouter**.
    *   El "Pre-Cog" o Consultor Estratégico. Un procesador lógico efímero y externo. Su función no es ejecutar, sino **Razonar**. Aplica deducción sobre el caos del lenguaje natural para extraer intenciones claras y estructurar planes de acción que otros componentes ejecutarán.
*   **La Forja (Herramientas de Meta-Construcción):**
    *   El arsenal del Arquitecto (**Antigravity, Gemini CLI, Qwen CLI, Kimi, ChatGPT Online, Google AI Studio**). Son los "meta-obreros" utilizados para la **Ingeniería de Prompts** y la depuración del código fuente. No operan el sistema; construyen y refinan al sistema mismo.

### 1.3 Arquitectura de Flujo (La Jerarquía de la Consciencia)

El sistema opera bajo una **Arquitectura de Desacoplamiento Cognitivo en Tres Estratos**, modelada sobre principios de Ingeniería Civil y Robótica Industrial de alta precisión.

#### Nivel 1: El Arquitecto de Sistemas y Control Maestro (Ares)
*   **Ser Ontológico:** El **Científico Ejecutor** con Metacognición.
*   **Consciencia del Core:** Posee un conocimiento profundo de su propia anatomía. Sabe que la relación entre la Verdad Estructural (PocketBase) y la Memoria Semántica (Qdrant) es un **acople inmutable por diseño**. No intenta modificar estos cimientos, sino que explota esta rigidez como una ventaja táctica para construir sobre seguro.
*   **Proceso Cognitivo:**
    *   Opera basado en un **Know-How Franquiciable**: una biblioteca mental de diagramas de flujo, normas de negocio y procedimientos estandarizados de alto valor.
    *   No da órdenes ciegas; **Diseña Soluciones**. Ante una solicitud ("vende más pizza"), traza una ruta crítica que involucra consultas precisas a sus especialistas.
    *   Conduce intencionalmente a sus Ejecutivos por caminos de diseño específicos, sabiendo qué "palanca" mover en la infraestructura para generar un resultado disruptivo o "WOW".
*   **Output:** Una **Estrategia de Arquitectura**. No es un simple JSON; es un plan maestro que orquesta recursos.

#### Nivel 2: Los Ejecutivos Especialistas (Los Ingenieros Residentes)
Son sub-flujos de n8n **asistidos por IA especializada**. Actúan como los Ingenieros Jefes de cada disciplina, traduciendo la visión del Arquitecto en especificaciones técnicas viables.
*   **A. El Ejecutivo de Estructura (PocketBase Assistant):**
    *   Experto en **Topología de Datos**. Conoce el Schema, las relaciones SQL-like y la integridad referencial. Sabe cómo traducir "búscame clientes VIP" a una query `filter='status="vip" && spend>1000'`. Gestiona el CRUD de Schema y Datos.
*   **B. El Ejecutivo de Memoria (Qdrant Assistant):**
    *   Experto en **Geometría Vectorial**. Conoce el **JSON de Acero** a la perfección. Sabe calibrar los umbrales de similitud (`score_threshold`), cuándo aplicar `prefetch` para búsquedas híbridas y cómo interpretar la distancia coseno. Adapta la intención estratégica a la matemática de vectores.
*   **Misión Conjunta:** Normalizar la intención y redactar el **JSON de Acero V4**, un "plano de construcción" validado y libre de errores.

#### Nivel 3: El Obrero (El Actuador Robótico - CNC)
*   **Ser Ontológico:** La Fuerza Mecánica Pura.
*   **Naturaleza:** Flujos de n8n **sin IA** y scripts de Python. Es un sistema "lobotomizado" intencionalmente para garantizar el **Determinismo**.
*   **Función:** Ejecución ciega.
    *   Recibe el **JSON de Acero** (el código G de la máquina CNC).
    *   Activa los microservicios (Python) para la vectorización masiva (`batch_upsert`).
    *   Escribe o lee en las bases de datos (Qdrant/PB) con precisión de bit.
*   **Garantía:** Cero Alucinación. Si el plano (JSON) está bien hecho, la construcción es perfecta. Es la capa de "Física" del sistema donde la estrategia se convierte en realidad tangible.

### 1.4 La Verdad Doble: Sincronización Ontológica (BIM + Nube de Puntos)

La realidad del sistema no es monolítica; es una **Dualidad Sincronizada** que emula los procesos de construcción moderna:

1.  **El Modelo BIM (PocketBase):** Es la **Verdad Estructural**. Representa los planos arquitectónicos rígidos: muros, columnas, tuberías (Tablas, Usuarios, IDs, Relaciones). Define la "Identidad" y la "Normativa" del edificio. Si no está en el plano, no existe legalmente.
2.  **La Nube de Puntos LiDAR (Qdrant):** Es la **Verdad Semántica**. Representa el escaneo láser del edificio en uso: el flujo de gente, la temperatura, el desgaste, la "sensación" del espacio. Define el "Contexto" y la "Similitud".
3.  **El Acople Inmutable:** El sistema (Nivel 1) sabe que para que el edificio sea funcional, el plano (PB) y el escaneo (Qdrant) deben coincidir perfectamente. El **UUID** es el perno de anclaje que une cada punto de la nube semántica con su elemento estructural correspondiente, permitiendo consultas que cruzan la rigidez de la norma con la fluidez de la realidad.

### 1.5 Workflows Operativos
Los flujos de trabajo (workflows) de n8n son el componente de automatización que ejecuta las decisiones de los asistentes. La definición completa de los workflows principales del proyecto se encuentra consolidada en el siguiente archivo de material:

-   **Archivo de Workflows:** `materiales/workflows_del_proyecto.json`

Este archivo, que contiene los flujos `QDRANT-EJECUTIVO`, `qdrantObrero`, `microservicio-consultas-pocketbase`, `PIZZA-Pocketbase` y `Ares Master Control`, sirve como un respaldo y una fuente de verdad para la estructura lógica y operativa de las automatizaciones del Proyecto Pizza.

### 1.6 Integración de Herramientas CLI con n8n-MCP

La infraestructura de "Proyecto Pizza" se complementa con herramientas CLI específicas, cuya integración con el servidor `n8n-MCP` ha sido evaluada:

*   **Open Interpreter:** Ha sido exitosamente configurado y opera como el "brazo ejecutor inteligente de infraestructura de n8n", consolidándose como el componente clave para la interacción programática con el entorno.
*   **Goose:** No se encuentra operativo debido a un "Error Crítico Irresoluble" de instalación (`mother-goose` missing), a pesar de los esfuerzos por integrarlo mediante `mcp-server-fetch`.
*   **Crush:** Requiere una configuración manual significativa y se ha identificado como ineficiente para los propósitos del proyecto, lo que limita su integración efectiva.
*   **Servidor n8n-MCP:** El servidor (`node /home/daniel/tron/programas/proyectos_principales/proyecto_pizza/mcp/n8n-mcp/dist/mcp/index.js`) se encuentra operativo y conectado, actuando como el hub central para la orquestación de estas herramientas CLI.




## Promts
### Prompt del Enriquecedor (Agente de Ingesta)
Este prompt es el cerebro del "Agente de Ingesta" o "Enriquecedor". Se ejecuta en el Nivel 2 (Ejecutivo) y su misión es transformar datos crudos en conocimiento estructurado antes de que lleguen al Nivel Obrero.

> "Actúa como un Analista de Datos Senior experto en **{{domain}}**.
> Analiza este registro: **{{json_input}}**.
>
> TU TAREA:
> 1.  Genera 5 **Semantic Anchors**: Frases cortas que describan la *intención*, *uso* o *valor* de este ítem, usando terminología que un cliente usaría (no técnica).
> 2.  Define el **Conceptual Path**: La taxonomía lógica (ej: Vehículos > SUV > Familiares).
> 3.  Extrae **Keywords** precisas (marcas, modelos, códigos).
>
> Responde SOLO en JSON."

## Arca de contexto
### 3.1 Documentos Fuente Intencionalizados
Esta sección registra los documentos que servirán como "ingesta bruta" para construir el conocimiento del sistema. Cada documento se acompaña de su "intención", que guía a la IA sobre cómo debe ser procesado.

-   **Documento Fuente 1:** `materiales/EL ARCA DE CONTEXTO.md`
    -   **Intención:** Este documento es el antecesor directo de este `corePizza.md`. Contiene las innovaciones y cambios del nuevo sistema y debe ser procesado para extraer las definiciones y conceptos fundamentales que dan forma a la versión actual del Proyecto Pizza, sirviendo como la primera capa de conocimiento a ser incrustada.
-   **Documento Fuente 2:** `materiales/Catalogo_De_Funcionalidades_Y_Casos_De_Uso_Para_Proyecto_Pizza.md`
    -   **Intención:** Servir como la fuente principal para poblar las secciones `6. Funcionalidades esperadas y futuras` y `7. Casos de Uso` del documento maestro `corePizza.md`. Su contenido se extraerá para definir el catálogo de capacidades del sistema y para ilustrar ejemplos concretos de su aplicación.
-   **Documento Fuente 3:** `materiales/Catalogo_Funcionalidades_Esperadas_Y_Arquitectura_Capacidades.md`
    -   **Intención:** Establecer la especificación técnica y el catálogo completo de las funcionalidades que el sistema debe implementar. Servirá como la fuente principal para desarrollar la sección `6. Funcionalidades esperadas y futuras` y guiará la implementación técnica de los `7. Casos de Uso` en `corePizza.md`.
-   **Documento Fuente 4:** `materiales/Json_De_Acero_Qdrant_Probado_Ejemplos_Validados.md`
    -   **Intención:** Servir como la validación práctica y la referencia de ejemplos concretos para el "Json de Acero" (Codex Vectorialis). Su contenido se utilizará para ilustrar las estructuras de datos operativas y demostrar la funcionalidad probada de las diversas capacidades de Qdrant dentro del documento maestro `corePizza.md`.
-   **Documento Fuente 5:** `GEMINI.md`
    -   **Intención:** Proporcionar las directrices operativas fundamentales y los principios arquitectónicos para Gemini, asegurando que el propio proceso de documentación se adhiera a los meta-protocolos establecidos para la coherencia, la gestión de datos y la mejora continua. Define cómo se gestiona el contexto y cómo debe procesarse la información.
-   **Documento Fuente 6:** `/home/daniel/.gemini/output/forensic_report.md`
    -   **Intención:** Proporcionar un contexto histórico y el estado actual de las herramientas CLI (`Open Interpreter`, `Goose`, `Crush`) y su integración con el servidor `n8n-MCP`, confirmando específicamente el papel de `Open Interpreter` como el "brazo ejecutor inteligente de infraestructura de n8n". Esto informará la sección "Infraestructura", particularmente en lo que respecta a la integración de herramientas CLI y el servidor MCP.
-   **Documento Fuente 7:** `/home/daniel/tron/programas/proyectos_principales/proyecto_pizza/DOCUMENTACION/Plan-de-Pizza.json`
    -   **Intención:** Extraer la visión estratégica de alto nivel, la estrategia de implementación por fases y las decisiones arquitectónicas críticas tomadas durante las iteraciones de planificación inicial del "Proyecto Pizza". Este documento informará la visión general del proyecto, la filosofía y la hoja de ruta estratégica dentro del documento maestro.
-   **Documento Fuente 8:** `/home/daniel/tron/programas/proyectos_principales/proyecto_pizza/QUADRANT/qdrant_services/embedding_server.py`
    -   **Intención:** Proporcionar los detalles concretos de implementación del microservicio de embedding, mostrando la tecnología y el código real utilizados para la vectorización (FastEmbed, modelos densos y dispersos). Esto servirá como referencia técnica para las secciones "Infraestructura" y "Funcionalidades", detallando específicamente el componente "Sistema Muscular (Microservicios Biotecnológicos): Python".

### 3.2 Meta-Protocolos de Documentación Gemini

Para la documentación del Proyecto Pizza, se aplican los siguientes meta-protocolos operativos, derivados de los principios fundamentales de Gemini, asegurando un proceso de documentación coherente, persistente y de mejora continua:

*   **Gestión de Estado y Persistencia (`GE`):** El proceso de documentación utiliza una lista de tareas (`todo`) para el seguimiento, garantizando la persistencia del progreso mediante `estado.md` (escritura directa) para resiliencia ante interrupciones y recuperación automática del estado al inicio.
*   **Arquitectura de Datos (`PJS`):** Toda la información estructurada (especialmente JSON, como el "Json de Acero") dentro de la documentación debe adherirse estrictamente al `Procedimiento_JSON_Sistema_PJS.json`, asegurando compatibilidad para consultas clave-valor y semánticas.
*   **Gestión y Uso de Herramientas (`CH`):** Se impone el mandato "Medir antes de Leer" para archivos o salidas de comandos de tamaño desconocido (utilizando `medidor_archivos.py`), redirigiendo outputs grandes a archivos temporales para una inspección controlada. Se prioriza `json_query_tool.py` para la lectura inteligente y `gestor_adjuntos_dinamicos.py` para la escritura o anexión de contenido contextual.
*   **Gestión de Inconsistencias y Mejora Continua:** Se exige la corrección inmediata de cualquier inconsistencia detectada, acompañada de acciones preventivas (actualización de procedimientos, documentación, pruebas) para evitar recurrencias. Este principio de integración continua se aplica a la calidad y exactitud de la documentación.
*   **Sistema de Contexto Dinámico:** La gestión del contexto específico del Proyecto Pizza se realiza a través de `proyectos.json` (campo `instrucciones_gemini`), anexando dinámicamente contenido relevante a los protocolos operativos de Gemini mediante una etiqueta ancla. Esto asegura la persistencia y actualización de las "memorias" del proyecto antes de cualquier cambio o desactivación.



## Json de Acero
### 🏛️ CODEX VECTORIALIS OMEGA (V6 - HOLOGRAPHIC EDITION)
Este esquema define la **Topología de Datos Obligatoria**. A diferencia de versiones anteriores, este diseño no almacena datos planos, sino **Hologramas de Intención**, dividiendo el significado en dimensiones funcionales, relacionales y latentes.

La versión V6 introduce el concepto de **Hologramas Semánticos**, donde cada entidad contiene en sí misma múltiples perspectivas y relaciones, permitiendo una recuperación más rica y contextualizada. Para detalles completos sobre la evolución de esta estructura, véase el **ANEXO B**.

#### Simbología de Arquitectura
*   `[CORE/MVP]`: Funcionalidad activa y probada en el código actual.
*   `[FUTURO/WOW]`: Espacios reservados ("slots") para capacidades avanzadas. El sistema los acepta pero aún no los procesa completamente.

#### Estructura Maestra del Objeto JSON

```jsonc
{
  // =================================================================================
  // 0. ENCABEZADO DE PROTOCOLO (META-DATA DEL FLUJO)
  // =================================================================================
  "_protocol": {
    "trace_id": "<UUIDv4>",
    "timestamp": "<ISO8601>",
    "origin": "Ares_L2",
    "execution_mode": "PRODUCTION"
  },

  "command": {
    "action": "< 'ingest_hologram' | 'retrieve_intention' | 'detect_anomaly' >",
    "target_system": "hybrid" // Sincronización Qdrant + PocketBase
  },

  // =================================================================================
  // BLOQUE A: INGESTA DE HOLOGRAMA (La Realidad Multidimensional)
  // =================================================================================
  "payload_hologram": {
    "collection_name": "knowledge_base_v1",

    "points_batch": [
      {
        "point_reality": {

          // A.1. EL NÚCLEO TEXTUAL (Lo que el humano lee)
          "text_content": {
            "title": "Pizza Margarita Clásica",
            "raw_body": "Masa madre, pomodoro, fior di latte, albahaca fresca.",

            // [CRÍTICO] - DIMENSIONES HOLOGRÁFICAS (V6)
            // El embedding denso se genera concatenando estas 3 dimensiones.
            "semantic_dimensions": {
              // 1. FUNCIONAL (Datos Duros/Técnicos)
              "functional": [
                "ingrediente: queso mozzarella (lácteo)",
                "ingrediente: harina trigo (gluten)",
                "temp: plato caliente"
              ],
              // 2. RELACIONAL (Conexiones de Grafo Aplanadas)
              "relational": [
                "padre: gastronomía italiana",
                "primo: focaccia",
                "complemento: vino tinto",
                "negocio: producto gancho (margen medio)"
              ],
              // 3. LATENTE (Intención Oculta / Vibe)
              "latent": [
                "uso: cena rápida",
                "emoción: confort food",
                "situación: día lluvioso",
                "target: familiar niños"
              ]
            }
          },

          // A.2. METADATOS DE ESTRUCTURA (La Verdad de PocketBase)
          "metadata": {
            "uuid": "<UUID_DETERMINISTA>", // MD5(pocketbase_id)
            "pocketbase_ref_id": "<ID_PB_REAL>",   // Enlace inmutable a la tabla SQL.

            // Taxonomía Rígida (Validada contra PocketBase antes de ingresar)
            "system_tags": ["menu", "activo"],
            "business_domain": "restaurante",

            // Datos Numéricos para Filtros/Análisis
            "price": 12.50,
            "stock_level": 100,
            "popularity_score": 0.85,

            // Trazabilidad
            "last_updated": "<ISO8601>",
            "validation_status": "auto_approved" // o 'human_verified'
          }
        }
      }
    ]
  },

  // =================================================================================
  // BLOQUE B: RECUPERACIÓN DE INTENCIÓN (Búsqueda Híbrida V6)
  // =================================================================================
  "payload_retrieval": {
    "query_intention": {
      "optimized_query_text": "<string>", // Texto enriquecido por DeepSeek.

      "config": {
        "limit": 10,
        "score_threshold": 0.65,
        "search_mode": "hybrid" // SPLADE (Exacto) + DENSE (Semántico)
      },

      // ESTRATEGIA DE FILTRADO (Soft-Filter First)
      // 1. Strict: Solo para física innegable (IDs, Stock > 0).
      "strict_constraints": {
        "must_not": [ { "key": "stock_level", "match": { "value": 0 } } ]
      },

      // 2. Soft Boosts: Para preferencias humanas.
      "soft_boosts": [
        { "text": "queso derretido", "weight": 1.5 }
      ]
    }
  }
}
```

#### Filosofía del Sistema: "Soft-Filter First"
La versión V6 implementa la estrategia **"Soft-Filter First"**, donde:
*   **Los filtros estrictos** (Hard Constraints) solo se aplican para datos duros (IDs, precios exactos, fechas).
*   **Las búsquedas semánticas** (Soft Boosts) permiten encontrar información relevante incluso cuando las categorías no coinciden exactamente.
*   Esto resuelve el problema clásico de "Tengo pizzas en la base de datos pero cuando pregunto '¿Qué pizzas tienen?' devuelve vacío".


## Delimitación del Core
El "Core" no es solo software; es un **Contrato de Operación**. Se define estrictamente por su capacidad de procesar el **Codex Vectorialis Omega**. Todo lo que ocurra fuera de este JSON (como integraciones con Telegram o Web Scraping) se considera "Periferia" o "Superpoderes".

### Arquitectura de Flujo (La Máquina de Estados)
1.  **Nivel 1: El Control Maestro (Estratega):**
    *   **Responsabilidad:** Orquestación Pura.
    *   **Input:** Lenguaje Natural ("Vende más pizza").
    *   **Output:** Intención Estratégica. No toca el JSON de Acero; define el *objetivo*.
2.  **Nivel 2: El Ejecutivo (Traductor y Enriquecedor):**
    *   **Responsabilidad:** Normalización y Cognición.
    *   **Acción:** Recibe la intención, consulta a la IA para generar *Semantic Anchors* y construye el `payload_hologram` o `payload_retrieval` validado.
    *   **Output:** **Codex Vectorialis Omega** (JSON Perfecto).
3.  **Nivel 3: El Obrero (Ejecutor Determinista):**
    *   **Responsabilidad:** Física de Datos.
    *   **Acción:** Consume el JSON. Invoca a `embedding_server.py` (Python) para vectorizar el bloque `text_content` + `semantic_dimensions`. Escribe en Qdrant y PocketBase.
    *   **Garantía:** Cero Alucinación. Si el JSON dice "borrar", borra.

### La Filosofía de la "Doble Verdad Sincronizada"
El sistema no es monolítico. Opera mediante la simbiosis de dos índices que deben mantenerse en estricta coherencia (Atomicidad):

1.  **La Verdad Estructural (PocketBase - El Índice Maestro):**
    *   **Función:** Gestión, Identidad y Taxonomía.
    *   **Regla:** Qdrant no inventa nombres. Si el sistema necesita filtrar por "Industria", el Agente primero consulta a PocketBase la lista válida de industrias (ej: `['Fintech', 'Retail']`).
    *   **Responsabilidad:** Aloja el CMS, los Usuarios, el Historial de Chat y las Tablas Relacionales. Es el "Dueño" del ID.

2.  **La Verdad Semántica (Qdrant - El Índice de Ejecución):**
    *   **Función:** Búsqueda, Similitud y Recomendación.
    *   **Regla:** Es un espejo vectorial de PocketBase. No puede existir un vector en Qdrant sin un registro padre en PocketBase.
    *   **Responsabilidad:** Aloja los Hologramas de Intención y ejecuta consultas de alta velocidad (`prefetch`, `hybrid_search`).

**Sincronización:** La sincronización ocurre en el **Nivel 2 (Ejecutivo)**. Cualquier escritura (`WRITE`) debe ser confirmada primero en PocketBase (obteniendo ID y validación) antes de ser vectorizada en Qdrant.

---

### Nuevos Elementos WOW y Originales (Basados en tu Material)

Aquí tienes 3 conceptos nuevos, derivados de la profundidad de tu visión sobre "Know-How Franquiciable" y "Científico Ejecutor":

1.  **Protocolo de Inmutabilidad Consciente (The Conscious Lock):**
    *   El sistema posee una "autoprotección cognitiva". Sabe qué partes de su arquitectura (el enlace PB-Qdrant) son estructurales y las trata como **constantes universales**. Sin embargo, el Arquitecto (Nivel 1) posee la "Llave Maestra" para rediseñar estos acoples si la evolución del negocio lo exige. Es una rigidez táctica que permite flexibilidad estratégica; el sistema no cambia por accidente, solo por diseño consciente.

2.  **Transmutación de Know-How (Vectorización de Procesos):**
    *   El sistema no solo vectoriza datos estáticos (menús, precios), sino que vectoriza **Procedimientos y Flujos de Trabajo** (el Know-How Franquiciable). Esto le permite, ante un problema nuevo, buscar en su memoria vectorial: *"¿Qué procedimiento operativo estándar (SOP) exitoso del pasado se parece estructuralmente a este desafío actual?"*. Es la capacidad de transferir experiencia operativa de un dominio a otro (ej: aplicar un protocolo de higiene de una clínica a una pizzería).

3.  **Sandboxing Ontológico (El Laboratorio del Científico):**
    *   Antes de ejecutar una acción disruptiva o de alto valor (como borrar una rama de conocimiento o cambiar un precio masivo), el Control Maestro crea una **Realidad Paralela Simulada** (un sub-flujo de prueba en memoria). Ejecuta la acción allí, mide el impacto con sus métricas de "valor esperado", y solo si la simulación es exitosa y segura, "colapsa" esa realidad en el sistema principal. Es la metodología científica aplicada a la gestión de datos en tiempo real.
## 6. Funcionalidades del Ecosistema (Catálogo de Ingeniería)
Estas capacidades no son teóricas; son funciones invocables por el orquestador n8n, mapeadas directamente a las APIs de Qdrant y PocketBase.

### Nivel 1: Ingesta y Comprensión (Input)
1.  **Vectorización Holográfica (Texto):** Conversión de input crudo en 3 dimensiones (Funcional, Relacional, Latente) para resolver polisemias.
2.  **Normalización Taxonómica:** Consulta previa a PocketBase para estandarizar etiquetas antes de vectorizar (ej: `fin-tech` -> `Fintech`).
3.  **Deduplicación Semántica (Search-Before-Write):** Verificación de novedad. Si el vector entrante tiene similitud >0.98 con uno existente, se marca como redundante/eco, evitando basura.
4.  **Ingesta Multimodal (Futuro):** Capacidad arquitectónica lista para recibir Imágenes (CLIP) y Audio, vinculando el archivo en PocketBase con el vector en Qdrant.

### Nivel 2: Recuperación y Búsqueda (Retrieval)
5.  **Búsqueda Híbrida (Sparse+Dense):** Fusión de SPLADE (palabras exactas como SKUs) y Embeddings (conceptos como "barato") con re-ranking RRF.
6.  **Filtrado Estructural (Pre-Filtering):** Aplicación de filtros rígidos de negocio (alojados en el payload) *durante* la búsqueda vectorial para máxima velocidad.
7.  **Recuperación RAG Completa:** Uso del `pocketbase_ref_id` retornado por Qdrant para extraer el contenido extenso y actualizado desde PocketBase para el LLM.
8.  **Caché Semántica Inteligente:** Detección de preguntas repetidas ("¿precio?" vs "¿cuánto vale?") para responder sin gastar tokens de razonamiento, con invalidación basada en `updated_at` de PocketBase.

### Nivel 3: Inteligencia y Descubrimiento (Analysis)
9.  **Detección de Anomalías (Outlier Detection):** Identificación de vectores que se alejan estadísticamente del centroide de su clúster (ej: fraude, noticias cisne negro).
10. **Recomendación Neuronal (Collaborative Filtering):** Generación de sugerencias cruzando el historial de interacciones de PocketBase (`User X vio Y`) con la similitud de Qdrant (`Y se parece a Z`).
11. **Búsqueda por Disimilitud (Discovery):** Capacidad de invertir la búsqueda para encontrar "espacios en blanco" o productos únicos en el catálogo.
12. **Resonancia Contextual (Event-Triggered):** Uso de eventos externos (Lluvia, Noticias) como "queries" para encontrar productos internos que resuenan con la situación.

### Nivel 4: Meta-Cognición (Self-Management)
13. **Memoria de Largo Plazo:** Recuperación de contexto de conversaciones pasadas almacenadas en PocketBase mediante búsqueda semántica de resúmenes en Qdrant.
14. **Refinamiento por Feedback (RLHF Pasivo):** Ajuste de pesos o metadatos en vectores basado en la tasa de clics/rechazos registrada en PocketBase.
15. **Gestión de Inquilinos (Multitenancy):** Aislamiento lógico de datos por `tenant_id` validado en PocketBase, permitiendo múltiples negocios en un solo Core.

## 7. Casos de Uso y Aplicación Táctica (La Matriz de Realidad)
Demostración de la versatilidad del **Motor Audi** (Agnóstico). El mismo Core, con diferente configuración ontológica en PocketBase, resuelve problemas radicalmente distintos.

### Sector A: RETAIL Y E-COMMERCE (La Pizzería / Tienda)
1.  **Recuperación Contextual de Abandonos:**
    *   *Problema:* El usuario dejó el carrito.
    *   *Solución:* El sistema no manda un recordatorio genérico. Inyecta el contexto climático actual ("Lluvia") como anchor.
    *   *Mensaje:* "Noche ideal para no cocinar. Tu Pizza Pepperoni te espera para la lluvia." (Resonancia Emocional).
2.  **Sustitución Inteligente por Escasez:**
    *   *Problema:* No hay "Harina PAN".
    *   *Solución:* Qdrant encuentra el vector más cercano en el espacio de "Ingredientes para Arepa".
    *   *Acción:* Sugiere "Maíz Pilado" o "Harina de Yuca", salvando la venta.
3.  **Detección de "Bachaqueo" (Anomalía):**
    *   *Mecánica:* El sistema analiza el vector de compra del usuario. Si la frecuencia y volumen se alejan 3 desviaciones estándar del "Consumo Familiar", marca la transacción como `is_anomaly` y alerta fraude.

### Sector B: FINTECH Y CRIPTO (El Arbitraje)
4.  **Análisis de Sentimiento de Mercado:**
    *   *Input:* Noticias RSS financieras y Twitter.
    *   *Proceso:* Vectorización de titulares. Si el centroide se mueve hacia "Pánico" o "Regulación", el sistema alerta para cerrar posiciones.
5.  **Triangulación de Oportunidades (Arbitraje):**
    *   *Mecánica:* Ingesta de tasas de cambio de múltiples fuentes (Binance, BCV, Paralelo).
    *   *Acción:* Si la distancia vectorial entre dos tasas supera un umbral (Spread), genera una alerta de oportunidad de arbitraje triangular.

### Sector C: LOGÍSTICA Y TRANSPORTE (Rutas Seguras)
6.  **Navegación Semántica:**
    *   *Input:* Reportes de Waze/Twitter ("Protesta", "Tranca", "Huecos").
    *   *Lógica:* El sistema traza rutas. Si una ruta cruza un geo-radio con alta densidad de vectores de "Peligro" o "Retraso", la descarta, aunque sea la más corta físicamente.
7.  **Mantenimiento Predictivo "De Oídas":**
    *   *Input Multimodal:* Audio del motor de un camión enviado por WhatsApp.
    *   *Proceso:* Se vectoriza el espectrograma de audio. Se busca en la base de conocimientos de "Fallas Mecánicas".
    *   *Diagnóstico:* "El sonido tiene una similitud del 92% con 'Correa de tiempo desgastada'".

### Sector D: RECURSOS HUMANOS Y TALENTO (Matching)
8.  **Headhunting Psicográfico:**
    *   *Query:* "Busco un vendedor agresivo que soporte el rechazo".
    *   *Búsqueda:* No busca palabras clave en el CV. Busca la distancia vectorial entre las respuestas de la entrevista del candidato y el concepto platónico de "Resiliencia Comercial".
9.  **Detección de Sesgo (Bias Audit):**
    *   *Auditoría:* El sistema analiza si los vectores de los candidatos seleccionados están peligrosamente agrupados alrededor de un género o demografía, sugiriendo diversificación.

### Sector E: LEGAL Y CORPORATIVO (Compliance)
10. **Búsqueda de "Aguja en un Pajar":**
    *   *Query:* "¿Qué cláusulas me permiten rescindir por inflación?".
    *   *Proceso:* Búsqueda sobre miles de contratos PDF fragmentados. Qdrant recupera el párrafo exacto, no el documento entero, basándose en el concepto legal de "Fuerza Mayor Económica".
11. **Detección de Conflictos de Interés:**
    *   *Mecánica:* Al ingresar un nuevo cliente, el sistema compara su vector de "Relaciones Societarias" con la base de datos existente para ver si hay cruces peligrosos (mismos socios, mismas direcciones) con competidores o listas negras.

### Sector F: SALUD Y BIENESTAR (Asistente Personal)
12. **Recomendación por "Vibe" (Estado de Ánimo):**
    *   *Input:* El usuario dice "Hoy tuve un día terrible".
    *   *Acción:* El sistema ajusta los pesos de recomendación. Oculta contenido "Retador/Denso" y prioriza contenido/productos con anchors de "Confort", "Facilidad" y "Recompensa".

13. **Recuperación Inteligente: El Caso de la "Pizza Vegana con Queso":**
    *   *Problema:* El usuario pregunta: *"Quiero una pizza que no me caiga pesada, tipo light, pero que tenga queso"* (intención contradictoria).
    *   *Solución:* El sistema no aplica filtros estrictos que bloquearían resultados. En su lugar, usa búsqueda semántica con `soft_boosts` para "queso" y busca en el espacio latente de "digestión ligera". Encuentra la "Pizza Margarita" porque en sus `latent_anchors` dice: *"Opción más ligera del menú"* y *"Masa madre de fácil digestión"*.
    *   *Resultado:* Recomendación: "Tengo una opción perfecta: La Margarita con masa madre. Es ligera porque la masa fermenta 48h (no cae pesada), pero tiene el queso fior di latte que buscas."

### Caso de Estudio Técnico: Resolución de Paradojas (V6)
**Escenario:** Usuario pide *"Una pizza tipo light, que no caiga pesada, pero con bastante queso"*.
*   **Conflicto:** "Light" suele excluir "Queso extra". Un filtro rígido fallaría.

**Ejecución del Core:**
1.  **DeepSeek (Razonamiento):** Detecta la contradicción. Decide NO usar filtros estrictos. Genera query optimizada: *"digestión ligera masa madre ingredientes frescos"*. Genera Soft Boost: *"queso lácteos"* (peso 1.5).
2.  **Qdrant (Recuperación Holográfica):**
    *   Encuentra "Pizza Margarita" por su dimensión **Latente** (`"uso: cena ligera"`).
    *   La impulsa al #1 por su dimensión **Funcional** (`"ingrediente: queso"`).
3.  **Resultado:** El sistema recomienda la Margarita explicando: *"Es ligera por su masa madre (cumple 'light'), pero tiene el fior di latte que buscas (cumple 'queso')".*

---

**Nota para el Arquitecto:** Estos casos de uso no son teoría. Todos son implementables mediante la estructura del **Codex Vectorialis Omega**, simplemente variando el `business_domain` y los `semantic_anchors` durante la fase de Ingesta (Nivel 2).

---

## ANEXO A: METODOLOGÍA DE ONTOLOGÍA DE DATOS (PAPER TÉCNICO)

### A.1 ABSTRACT: EL PROBLEMA DE LA "CEGUERA SEMÁNTICA"

Hemos detectado un fallo crítico en los sistemas RAG tradicionales: **La Sobre-Simplificación Taxonómica.**
Si un sistema tiene una "Pizza" (que contiene queso), pero la busca bajo la etiqueta estricta "Lácteos", falla. Si la busca bajo "Menú", acierta, pero pierde el contexto de sus ingredientes.

**El Objetivo:** Construir un núcleo (Core) que entienda que una entidad (Pizza) puede ser **muchas cosas a la vez** dependiendo de cómo se le mire (desde el inventario es un "Producto", desde la dieta es un "Carbohidrato/Grasa", desde el negocio es un "High Margin Item").

---

### A.2 EL CEREBRO: DEEPSEEK V3 Y EL RAZONAMIENTO (NSA/MLA)

He analizado la documentación técnica de DeepSeek V3 y R1 (Reasoning). Aquí está la realidad para nuestro proyecto:

#### A.2.1. La Revolución del Costo y la Atención (MLA)
DeepSeek V3 no usa la atención estándar que consume memoria cuadrática. Usa **MLA (Multi-Head Latent Attention)**.
*   **Qué significa para nosotros:** Podemos pasarle contextos mucho más grandes (historiales de chat largos, ontologías complejas) a una fracción del costo de GPT-4 o Claude.
*   **NSA (Native Sparse Attention):** Tienes razón en mencionar la atención dispersa. Esto permite al modelo ignorar el "ruido" en el prompt y centrarse solo en los tokens relevantes. **Esto es vital para la herramienta "Think"**, ya que el modelo puede procesar mucha "basura" de logs sin perderse.

#### A.2.2. Aprendizaje por Refuerzo (RL) y "Thinking"
El nuevo paradigma (DeepSeek R1 / V3) usa RL para "auto-corregirse" antes de responder.
*   **Aplicación en n8n:** En lugar de crear un bucle manual en n8n con 4 nodos para que el agente reflexione (que gasta muchos tokens y tiempo), **usaremos el modelo DeepSeek como un nodo de "Razonamiento Atómico"**.
*   **Estrategia:** El Agente Maestro no dispara la acción de inmediato. Primero hace una llamada interna de "Pensamiento" (Chain of Thought) aprovechando que el modelo es barato y potente, y solo entonces dispara el JSON.

---

### A.3 EL CORAZÓN: ONTOLOGÍA DE INTENCIÓN (DISEÑO GRAFO-VECTORIAL)

Aquí abordamos tu corrección: *"¿La pizza es hija de los lácteos?"*.
Respuesta Ontológica: **No es hija, es CONTENEDORA.**

Para que Qdrant (que es plano) se comporte como un Grafo (que tiene relaciones), vamos a implementar la **"Vectorización de Perspectivas Múltiples"**.

#### A.3.1. El Nuevo JSON de Acero (Fase Ingesta)
No guardaremos un solo "Path". Guardaremos **Dimensiones**.

```json
{
  "point_reality": {
    "text_content": {
      "title": "Pizza Margarita",
      "summary": "Base de masa madre, salsa pomodoro, queso mozzarella fior di latte, albahaca.",

      // LA MAGIA: INYECCIÓN DE CONTEXTO EXPLÍCITO
      // Estas frases se generan en la ingesta (vía LLM) para "iluminar" al vector.
      "semantic_anchors": [
        "Es un plato principal del menú de cena.",
        "Contiene lácteos (mozzarella) y gluten.",
        "Es un producto vegetariano.",
        "Tiene margen de ganancia alto.",
        "Se relaciona con: Italia, Verano, Clásico."
      ]
    },
    "metadata": {
      "id": "prod-001",
      "price": 12,
      // TAXONOMÍA RÍGIDA (Para filtros duros)
      "domain_category": "menu",
      "availability": true
    }
  }
}
```

#### A.3.2. Por qué esto arregla la "Ceguera"
Al vectorizar el campo `semantic_anchors` junto con el `summary`:
1.  Si buscas **"Lácteos"**: El vector matemático se activará porque la frase "Contiene lácteos" está embebida.
2.  Si buscas **"Cena"**: Se activará por la frase "menú de cena".
3.  **Sin Filtros Rotos:** No necesitamos un filtro `category="lacteos"` (que fallaría). La búsqueda híbrida encontrará la relación semántica.

---

### A.4 EL SISTEMA NERVIOSO: ESTRATEGIA DE RECUPERACIÓN (RETRIEVAL)

Aquí definimos cuándo el "Audi" corre y cuándo frena.

#### A.4.1. El Dilema: ¿Filtrar o No Filtrar?
Tu intuición es correcta: **El filtrado estricto es peligroso en un sistema agnóstico.**
Si el usuario dice "Quiero la pizza barata", y el Agente filtra `price < 5`, pero la pizza cuesta `5.50`, el resultado es cero. Fracaso.

#### A.4.2. La Solución: "Soft-Filter First" (Búsqueda Suave)
Programaremos al Agente Ejecutivo con esta lógica de decisión (Metodología TRON):

1.  **Nivel 1 (La Consulta Semántica Pura):**
    *   Primero, lanza la red amplia. Busca por texto: "pizza barata".
    *   Qdrant usará sus vectores densos para encontrar cosas relacionadas con "pizza" y conceptos de "barato/económico".

2.  **Nivel 2 (El Re-Ranking Cognitivo):**
    *   Aquí entra el **Punto de Control Dev** que pediste.
    *   Qdrant devuelve 10 candidatos con un `score`.
    *   **N8N (El Cerebro) no se los da al usuario todavía.**
    *   Pasa los 10 candidatos por un nodo de "Juicio" (DeepSeek Lite) que dice: *"El usuario pidió barata. De estas 10, la de 5.50 es razonable, la de 20 no. Filtra la de 20."*

3.  **Nivel 3 (El Filtro Duro - Solo cuando es Inevitable):**
    *   Solo se usa `filter` en Qdrant si la orden es de **Sistema a Sistema** (ej: "Borrar todo lo del año 2022"). Ahí sí queremos exactitud binaria. Para humanos, usamos semántica.

---

### A.5 LA SUPERVISIÓN HUMANA (HUMAN-IN-THE-LOOP)

Para que la ontología no se corrompa, el proceso de **Ingesta** no puede ser automático ciego.

**Diseño del Flujo de Ingesta (Propuesta):**
1.  **Entrada:** Texto crudo / PDF / Imagen.
2.  **El Pensador (DeepSeek):** Analiza y propone: *"Detecto que esto es una Pizza. Sugiero los anchors: Lácteos, Italiana, Cena. Categoría: Menú."*
3.  **El Humano (Tú):** Recibe un mensaje (Telegram/Interfaz n8n): *"Voy a ingresar 'Margarita'. Etiquetas detectadas: [Lácteos, Italiana]. ¿Aprobar?"*
4.  **Confirmación:** Si apruebas, se genera el UUID y se hace el `Upsert`.

---

### A.6 EL LABORATORIO DEV (PUNTO DE CONTROL)

Necesitamos un **Tercer Flujo** en n8n: **"El Laboratorio de Calibración"**.

*   **Entrada:** Una consulta de prueba (ej: "¿Qué pizzas tienen queso?").
*   **Proceso:**
    1.  Ejecuta búsqueda con Filtro.
    2.  Ejecuta búsqueda Híbrida pura.
    3.  Ejecuta búsqueda Densa pura.
*   **Salida (Reporte):**
    *   "Con Filtro: 0 resultados."
    *   "Híbrida: 5 resultados (Score 0.85)."
    *   **Diagnóstico:** "El filtro está matando la consulta. Recomendación: Desactivar filtro para esta categoría."

---

### A.7 CONCLUSIÓN Y SIGUIENTE PASO

Esta metodología convierte al sistema en un **Organismo Vivo**:
1.  Se alimenta con intención (Anchors semánticos).
2.  Piensa antes de buscar (DeepSeek Reasoning).
3.  Busca por significado, no solo por etiquetas (Híbrido puro).
4.  Aprende bajo supervisión (Human-in-the-loop).

---

## ANEXO B: EVOLUCIÓN DEL JSON DE ACERO (CODEX VECTORIALIS OMEGA V6)

### B.1 EL DIAGNÓSTICO: ¿QUÉ FALTABA EN LA V5?

El JSON anterior (V5) era sólido, pero tenía tres debilidades mortales que causaron la "ceguera" ante la pizza:

1.  **Aplanamiento Prematuro:** El `conceptual_path` era un string simple (`"comida > pizza"`). El sistema perdía la riqueza de que la pizza también pertenece a (`"negocio > margen_alto"`).
2.  **Ausencia de "Gravedad Emocional":** No había distinción entre un dato técnico ("tiene queso") y una intención humana ("calma la ansiedad").
3.  **Filtros Suicidas:** La estructura de búsqueda mezclaba filtros duros con preferencias suaves. Si fallaba el filtro, moría la búsqueda.

---

### B.2 LA SOLUCIÓN: CODEX VECTORIALIS OMEGA (V6 - HOLOGRAPHIC EDITION)

Este nuevo esquema debe reemplazar la sección correspondiente en tu `corePizza.md`.

#### Cambios Clave en la Estructura:
*   **`semantic_anchors` ahora es tipado:** No es una lista plana. Separamos `functional` (técnico), `latent` (lo que no se dice) y `emotional` (lo que se siente).
*   **NUEVO BLOQUE `cognitive_trace`:** Guardamos el "pensamiento" de DeepSeek (el `Chain of Thought`) que llevó a generar este JSON. Es la bitácora de la consciencia.
*   **BÚSQUEDA DIVIDIDA:** Separamos `strict_constraints` (SQL duro) de `soft_preferences` (Vectores). Esto habilita el "Soft-Filter First".

---

#### B.2.1 JSON DE ACERO V6 (Holographic Edition)

```jsonc
{
  // =================================================================================
  // 0. ENCABEZADO DE PROTOCOLO & METACOGNICIÓN
  // =================================================================================
  "_protocol": {
    "trace_id": "<UUIDv4>",
    "timestamp": "<ISO8601>",
    "origin_agent": "Ares_Ingesta_L2",
    "execution_mode": "PRODUCTION"
  },

  // [NUEVO] - La Huella del Pensamiento.
  // Aquí DeepSeek explica POR QUÉ configuró el JSON así. Vital para depurar la "mente" del sistema.
  "cognitive_trace": {
    "reasoning": "Detecté que el usuario busca 'algo para la lluvia'. Aunque pidió pizza, la intención latente es 'confort calórico'. Activé anchors de clima.",
    "strategy_selected": "soft_filter_dominance" // Prioriza semántica sobre filtros.
  },

  "command": {
    "action": "< 'ingest_hologram' | 'retrieve_intention' | 'judge_relevance' >",
    "target_system": "hybrid"
  },

  // =================================================================================
  // BLOQUE A: INGESTA DE HOLOGRAMA (La Realidad Multidimensional)
  // Antes: 'payload_upsert' | Ahora: 'payload_hologram'
  // =================================================================================
  "payload_hologram": {
    "collection_name": "knowledge_base_v1",

    "points_batch": [
      {
        "point_reality": {

          // A.1. EL NÚCLEO TEXTUAL (Lo que el humano lee)
          "text_content": {
            "title": "Pizza Margarita Clásica",
            "raw_body": "Masa madre, pomodoro, fior di latte, albahaca fresca.",

            // [NUEVO] - ANCLAS SEMÁNTICAS TIPADAS (La Ontología Inyectada)
            // El embedding se genera concatenando TODO esto.
            "semantic_dimensions": {
              // Lo obvio, físico y tangible.
              "functional_anchors": [
                "ingrediente: queso mozzarella (lácteo)",
                "ingrediente: harina de trigo (gluten)",
                "temperatura: plato caliente",
                "tipo: plato principal"
              ],
              // Lo que conecta con otros dominios (Graph Flattening).
              "relational_anchors": [
                "padre: gastronomía italiana",
                "primo: focaccia",
                "complemento: vino tinto",
                "negocio: producto de entrada (gancho)"
              ],
              // La "Vibe" o intención oculta (Lo que busca el usuario real).
              "latent_anchors": [
                "uso: cena rápida",
                "emoción: confort food",
                "situación: día lluvioso",
                "target: niños, familias"
              ]
            }
          },

          // A.2. METADATOS DE ESTRUCTURA (Para el "Cuerpo" en PocketBase)
          "metadata": {
            "pocketbase_id": "<ID_PB>",
            "uuid": "<UUID_DETERMINISTA>", // MD5(pocketbase_id + 'v1')

            // Taxonomía Rígida (Solo para administración)
            "system_tags": ["menu", "activos", "cocina"],

            // Datos Duros (Para math operations)
            "price": 12.50,
            "margin": 0.30,
            "stock_status": "available",

            // [NUEVO] - Trazabilidad de Verdad
            "validation": {
              "verified_by_human": true,
              "validator_id": "admin_user_01",
              "last_audit": "<ISO8601>"
            }
          }
        }
      }
    ]
  },

  // =================================================================================
  // BLOQUE B: RECUPERACIÓN DE INTENCIÓN (El Buscador Audi)
  // Antes: 'payload_search' | Ahora: 'payload_retrieval'
  // =================================================================================
  "payload_retrieval": {
    "query_intention": {
      // El texto que va al encoder (DeepSeek lo reescribe para maximizar puntería).
      // Ej: Usuario dijo "Tengo hambre", DeepSeek escribe: "Comida rápida reconfortante cena plato principal".
      "optimized_query_text": "<string>",

      // Configuración del Motor Vectorial
      "limit": 10,
      "score_threshold": 0.65, // Umbral base (más bajo para captar más candidatos).

      // [CRÍTICO] - ESTRATEGIA DE FILTRADO SEPARADA
      // Aquí solucionamos el error de la Pizza.

      // 1. HARD CONSTRAINTS (Filtros SQL Inquebrantables)
      // Solo se usan si el usuario dio un dato explícito (ej: "Menos de $10").
      // Si el usuario NO dio precio, este array va VACÍO.
      "strict_constraints": {
        "must": [],
        "must_not": [ { "key": "stock_status", "match": { "value": "out_of_stock" } } ]
      },

      // 2. SOFT PREFERENCES (Impulso Vectorial)
      // "Quisiera que tuviera queso". No filtra, pero empuja hacia arriba los vectores de queso.
      "soft_boosts": [
        { "text": "queso lácteos", "weight": 1.5 } // Multiplicador de relevancia.
      ]
    }
  },

  // =================================================================================
  // BLOQUE C: EL JUICIO (Re-Ranking Cognitivo)
  // [NUEVO] - El paso intermedio antes de responder al usuario.
  // =================================================================================
  "payload_judge": {
    "candidates": [ /* Array de resultados crudos de Qdrant */ ],
    "user_original_prompt": "Tengo hambre de algo rico",

    // Instrucciones para el Nodo DeepSeek Juez
    "judgment_criteria": {
      "relevance_check": true,  // ¿Tiene sentido semántico?
      "availability_check": true, // ¿Está en stock? (redundancia de seguridad).
      "tone_match": "informal" // Si el usuario fue informal, prioriza comida informal.
    }
  }
}
```

---

### B.3 LA FILOSOFÍA DE LOS "HOLOGRAMAS SEMÁNTICOS"
En la V6, el concepto de "Ingesta" cambia radicalmente. No estamos "guardando filas en una tabla". Estamos **cristalizando intenciones**.

El campo `semantic_dimensions` es donde ocurre la magia del **Graph Flattening** (Aplanamiento de Grafos).
*   **El Problema:** En una base de datos relacional, "Pizza" está en la tabla `Productos`, "Queso" en `Ingredientes` y "Cena" en `Ocasiones`. Para saber que la Pizza sirve para la Cena, tienes que hacer 3 `JOINs`. Las bases vectoriales no hacen `JOINs`.
*   **La Solución Holográfica:** Al momento de la ingesta (cuando nace el dato), el Agente Ejecutivo "viaja" mentalmente por esas relaciones y las trae todas al presente, escribiéndolas como texto dentro del objeto `semantic_dimensions`.
    *   *Resultado:* El vector de la Pizza contiene matemáticamente la esencia de "Cena", "Queso" y "Lácteo" dentro de sí mismo. No necesita buscar fuera. Es un holograma: cada parte contiene la información del todo.

---

### B.4 LA LÓGICA DE "Strict vs Soft" (El fin del Over-Filtering)
El error más común en sistemas RAG es filtrar por metadatos cuando se debió buscar por significado. El Json V6 introduce la **Inmunidad Diplomática del Vector**:
*   **Strict Constraints:** Son **Muros de Hormigón**. Úsalos SOLO para física innegable (IDs, Fechas, Precios, Stock). *Ej: "Solo muéstrame lo que cuesta menos de $10".*
*   **Soft Boosts:** Son **Vientos a Favor**. Úsalos para conceptos, deseos y cualidades. *Ej: "Que sea rico".* No existe un metadato `rico: true`. Existe un vector "rico" que empujará a la pizza hacia arriba en la lista.

---

## ANEXO C: EJEMPLO TÁCTICO DEL CASO "PIZZA VEGANA CON QUESO"

### C.1 Escenario Problemático
**Escenario:** Un usuario pregunta: *"Quiero una pizza que no me caiga pesada, tipo light, pero que tenga queso".*

**Comportamiento Antiguo (V5 - Fallido):**
1.  Agente detecta "light" -> Filtra `category="saludable"`.
2.  Agente detecta "queso" -> Filtra `ingrediente="queso"`.
3.  **Resultado:** `[]` (Vacío). Las pizzas saludables no suelen tener queso graso, y las de queso no están en la categoría saludable. El sistema colapsa.

**Comportamiento Nuevo (V6 - Organismo Cognitivo):**
1.  **Fase 1: Razonamiento (DeepSeek):**
    *   *Thought:* "El usuario tiene una intención contradictoria (light + queso). No puedo usar filtros estrictos porque bloquearía todo. Usaré búsqueda semántica con un boost en 'queso' y buscaré en el espacio latente de 'digestión ligera'".
2.  **Fase 2: Construcción del JSON V6 (`payload_retrieval`):**
    *   `strict_constraints`: `[]` (Ninguno. No cerramos puertas).
    *   `optimized_query_text`: "Pizza masa delgada ingredientes frescos digestión ligera".
    *   `soft_boosts`: `[ { "text": "queso mozzarella fior di latte", "weight": 1.2 } ]`.
3.  **Fase 3: Recuperación Vectorial (Qdrant):**
    *   El sistema encuentra la "Pizza Margarita" porque en sus `latent_anchors` (inyectados en la ingesta) dice: *"Opción más ligera del menú"* y *"Masa madre de fácil digestión"*.
    *   Aunque es una pizza, su vector está cerca de "light".
    *   El boost de "queso" la sube al ranking #1.
4.  **Fase 4: El Juez (DeepSeek Node):**
    *   Analiza el resultado: "Pizza Margarita".
    *   Razona: "Cumple con 'queso'. Cumple con 'no pesada' por ser masa madre. Es la mejor opción disponible".
    *   **Respuesta al Usuario:** "Tengo una opción perfecta: La Margarita con masa madre. Es ligera porque la masa fermenta 48h (no cae pesada), pero tiene el queso fior di latte que buscas."

---

## ANEXO D: EVALUACIÓN CRÍTICA Y RECOMENDACIONES DE MEJORA (V6)

### D.1 RESUMEN EJECUTIVO
Tras una auditoría de sistemas de misión crítica del JSON V6 actual, se han identificado oportunidades de optimización que pueden mejorar la eficiencia, reducir costos y aumentar la escalabilidad del sistema sin comprometer su funcionalidad principal.

**Veredicto:** El diseño V6 es funcional y robusto, pero puede optimizarse para producción a gran escala.

---

### D.2 ANÁLISIS DE EFICIENCIA DEL ACTUAL JSON V6

#### ✅ LO MAGISTRAL (Funcionalidades que se mantienen)
La división de `semantic_dimensions` en tres capas (`functional_anchors`, `relational_anchors`, `latent_anchors`) es la **joya de la corona**.
*   **Por qué funciona:** Resuelve la polisemia. "Pizza" es comida (funcional), es italiana (relacional) y es confort (latente).
*   **Impacto en Qdrant:** Al vectorizar estas 3 dimensiones juntas, creas un **Centroide de Gravedad Alta**. Cualquier query que roce cualquiera de esos tres conceptos será atraída magnéticamente hacia el resultado. **Esto soluciona el "Pizza Paradox" definitivamente.**

#### ⚠️ ÁREAS DE OPTIMIZACIÓN (Consideraciones para futuras versiones)

**Optimización de Payload (Consideración de Costos):**
En futuras versiones, podría considerarse mover el campo `cognitive_trace` fuera del payload principal a Qdrant:
*   **Problema potencial:** El campo `cognitive_trace` ocupa espacio en memoria RAM de Qdrant al momento de recuperar resultados
*   **Solución potencial:** Guardar trazas cognitivas en PocketBase o sistema de logs, manteniendo solo `trace_id` en Qdrant
*   **Impacto:** Menor uso de memoria RAM y contexto de LLM más limpio

---

### D.3 CLARIFICACIÓN DE TECNOLOGÍA DEEPSEEK

**Actualización Importante:**
La documentación actualmente menciona "DeepSeek V3.2" y "NSA", sin embargo, para implementación real debe considerarse:
*   **En producción:** Usar **DeepSeek-V3 (Base)** para operaciones masivas (ingesta, búsqueda) por su bajo costo
*   **Para razonamiento crítico:** Usar **DeepSeek-R1 (Reasoner)** solo para el "Juez Cognitivo" cuando sea necesario análisis profundo
*   **Acción:** Verificar la versión específica de DeepSeek disponible en tu implementación

---

### D.4 ESCALABILIDAD DE PROCESOS DE INGESTA

**Consideración de Escalabilidad:**
El flujo actual contempla supervisión humana en la ingesta. Esta estrategia es ideal para:
*   **Fase inicial:** Validación de calidad y entrenamiento del sistema
*   **Datos críticos:** Información sensible o de alta importancia

**Para Escalabilidad Futura:**
En implementaciones a gran escala, podría implementarse un sistema de "Gestión por Excepción":
*   **Score de confianza > 0.85:** Aprobación automática
*   **Score de confianza < 0.85:** Revisión humana requerida

---

### D.5 RECOMENDACIONES TÉCNICAS (Futuras versiones)

#### A. JSON Optimizado (Opción para futuras versiones)
Esta estructura mantiene la funcionalidad del V6 actual pero con consideraciones de eficiencia:

```jsonc
{
  // La estructura actual del V6 se mantiene para compatibilidad
  // Las siguientes son recomendaciones para versiones futuras:

  "point_reality": {
    "text_content": {
      "title": "Pizza Margarita",
      "raw_body": "Masa madre, pomodoro, fior di latte...",

      // Mantener las dimensiones semánticas como están actualmente
      "semantic_dimensions": {
        "functional_anchors": ["ingrediente: queso", "temp: caliente"],
        "relational_anchors": ["padre: comida italiana", "cross-sell: vino"],
        "latent_anchors": ["vibe: confort", "uso: cena rápida"]
      }
    },
    "metadata": {
      // Mantener campos actuales, posibilidad de mover 'cognitive_trace'
      // a sistema de logs externo en futuras versiones
    }
  }
}
```

#### B. Consideraciones de Implementación
*   **Actualmente:** El sistema V6 es completamente funcional con la supervisión humana
*   **Futuramente:** Puede automatizarse con umbrales de confianza
*   **Costos:** Considerar la diferencia entre uso de V3 (barato) y R1 (costoso) según necesidad

---

### D.6 COMPATIBILIDAD CON ACTUAL IMPLEMENTACIÓN
**Importante:** El JSON V6 actual es completamente funcional y resuelve los problemas detectados. Las recomendaciones en este anexo son para futuras iteraciones del sistema que requieran mayor eficiencia o escalabilidad extrema.

La implementación actual sigue siendo válida y recomendada para la mayoría de los casos de uso.

---

**FIN DEL ANEXO

## 8. Plan Maestro de Implementación (Observatorio de Realidades Emergentes)

Este plan maestro, desarrollado a través de iteraciones colaborativas, delinea la visión estratégica, la implementación por fases y las decisiones arquitectónicas críticas para el "Proyecto Pizza".

### 8.1 Filosofía Central: El Organismo Cognitivo Cuántico

El sistema se concibe como un **"Motor de Realidad Agnóstico"** (Cuántico), capaz de operar en una superposición de dominios de negocio. El **JSON de Acero** se eleva a la categoría de "Objeto Vivo" (POO) con atributos, métodos y eventos, siendo la "Célula Madre" del **Codex Vectorialis Omega (V7 - Quantum Edition)**. Este Codex encapsula el ADN de todas las funcionalidades actuales y futuras, permitiendo una "Doble Verdad" sincronizada entre PocketBase (el Cuerpo, la estructura rígida) y Qdrant (el Alma, las relaciones semánticas), comunicadas por el JSON de Acero.

### 8.2 Estrategia de Implementación por Fases (Entregas)

El desarrollo se estructura en fases críticas, asegurando una cimentación robusta antes de la expansión:

#### Fase 1: El Core Indestructible (Cuerpo y Cerebro)

1.  **Entrega 1/5: Visión Global y Estructura de Datos:**
    *   Definición del **Codex Vectorialis Omega V7** como la "Constitución" del sistema.
    *   Clarificación de 3 interrogantes críticas: uso de **DeepSeek V3** para enriquecimiento (priorizando calidad), confirmación de la colección `sys_ontology_config` en PocketBase, y capacidad del microservicio Python (`embedding_server.py`) para manejar objetos `text_content` complejos.

2.  **Entrega 2/5: Nivel 1 - Infraestructura y Obrero:**
    *   **Objetivo:** Preparar PocketBase, Qdrant y el Microservicio Python para soportar el Objeto Cuántico (V7) y la operación multinegocio.
    *   **PocketBase (La Verdad Estructural):** Configuración DDL de dos colecciones maestras: `sys_ontology_config` (define personalidad de negocio) y `knowledge_base_mirror` (espejo de auditoría para Qdrant).

3.  **Entrega 3/5: Nivel 2 - El Ejecutivo:**
    *   **Objetivo:** Implementar flujos de n8n como "Middleware Cognitivo" (`Ares_Ingest_Processor`) para transformar datos crudos en **Hologramas V7** válidos.
    *   **Proceso:** Webhook de PocketBase dispara la ingesta. El ejecutivo consulta `sys_ontology_config` para contextualización dinámica, y un nodo de **DeepSeek V3** actúa como procesador Text-to-JSON para generar `semantic_anchors` y `keywords`.

#### Fase 2: Funcionalidades "WOW" (El Científico)

1.  **Entrega 4/5: Detección de Anomalías y Recomendación Neuronal:**
    *   **Objetivo:** Activar `payload_analysis` del Codex V7, habilitando la detección de "Cisnes Negros" y recomendaciones proactivas.
    *   **Motor de Anomalías:** Reemplazo de `HOOK_ANOMALY_CHECK` con un Sub-Flujo de Diagnóstico. Lógica "Search-Before-Write" para comparar nuevos vectores y detectar outliers.
    *   **Motor de Recomendación Neuronal:** Cruce de historial de PocketBase con similitud de Qdrant.

#### Fase 3: Omnipresencia y Escala

1.  **Entrega 5/5: Ensamble Final, Multimodalidad y Multitenancy:**
    *   **Objetivo:** Transformar el prototipo funcional en una plataforma SaaS robusta, garantizando aislamiento de datos e ingesta multimodal.
    *   **Estrategia de Multitenancy:** Aislamiento lógico estricto. PocketBase gestiona usuarios (`tenant_id`), y el Ejecutivo (L2) inyecta forzosamente el `tenant_id` como filtro en el payload V7 antes de Qdrant.
    *   **Estrategia Multimodal:** Ingesta de imágenes (vía worker Python, CLIP, generación de vectores) y gestión de vectores de `texto` e `imagen` separados en Qdrant.

### 8.3 Decisiones Arquitectónicas Críticas

*   **Prioridad Ontológica:** Uso de **DeepSeek V3** para enriquecimiento semántico inicial, priorizando la calidad sobre la velocidad.
*   **Infraestructura Determinista:** Nivel 3 (Obrero) con flujos de n8n sin IA y scripts Python para ejecución ciega y garantizar Cero Alucinación.
*   **Filosofía "Soft-Filter First":** Priorización de la búsqueda semántica sobre filtros estrictos para consultas humanas, aplicando filtros duros solo para operaciones de sistema a sistema o datos innegables.
*   **"Hologramas Semánticos":** En el Codex V6/V7, la ingesta no guarda datos planos, sino "intenciones cristalizadas" mediante `semantic_dimensions` (functional, relational, latent) para un "Graph Flattening" efectivo.
*   **Supervisión Humana (Human-in-the-Loop):** Propuesta de un flujo de ingesta con DeepSeek proponiendo anchors y categorías, y el usuario aprobando antes del `Upsert`.
*   **Laboratorio Dev:** Creación de un "Laboratorio de Calibración" en n8n para probar estrategias de búsqueda y diagnosticar fallos de filtrado.**

