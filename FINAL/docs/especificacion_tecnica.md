# Especificación Técnica: Arquitectura de Memoria Cognitiva de Bajos Recursos (Cognee + Qdrant + Kuzu)

## 1. Visión General del Sistema
El objetivo es construir una "Capa de Memoria" para IA que funcione íntegramente en una computadora con **menos de 2.5 GB de RAM disponibles**. A diferencia de un RAG (Retrieval-Augmented Generation) tradicional que solo busca fragmentos de texto, este sistema utiliza **Cognee** para crear un **Grafo de Conocimiento** (vía Kuzu) y una **Base de Datos Vectorial** (vía Qdrant).

La principal innovación de este diseño es que **no utiliza una API externa para generar respuestas**. En su lugar, calibra la "relevancia" de la información recuperada del grafo y los vectores para entregar al usuario el contexto exacto y las relaciones lógicas detectadas, permitiendo que el sistema sea 100% privado, local y gratuito.

---

## 2. Configuración de Modelos (`models_config.yaml`)
Para determinar cuál es el mejor equilibrio entre velocidad y precisión, el sistema debe ser capaz de iterar sobre diferentes modelos de embedding. El script de prueba leerá este archivo YAML para configurar Cognee dinámicamente.

```yaml
# Matriz de Pruebas de Embeddings y Cognificación
# Este archivo permite al script de prueba cambiar el motor de "sentido" del sistema.

models:
  # 1. ALL-MINILM: La base de referencia. 
  # Ventaja: Consumo nulo (45MB). Desventaja: Poca profundidad semántica.
  - name: "all-minilm:latest"
    label: "All-MiniLM (Velocidad Base)"
    provider: "ollama"
    dimensions: 384
    prefix_doc: ""
    prefix_query: ""

  # 2. NOMIC EMBED v1.5: El estándar de la industria para modelos abiertos.
  # Ventaja: Muy eficiente en CPU gracias a FastEmbed (ONNX).
  - name: "nomic-ai/nomic-embed-text-v1.5"
    label: "Nomic v1.5 (FastEmbed)"
    provider: "fastembed"
    dimensions: 768
    prefix_doc: "search_document: "
    prefix_query: "search_query: "

  # 3. SNOWFLAKE ARCTIC v2.0: Diseñado específicamente para entornos empresariales.
  # Ventaja: Excelente para detectar matices en documentos técnicos.
  - name: "snowflake-arctic-embed2:latest"
    label: "Snowflake Arctic v2.0"
    provider: "ollama"
    dimensions: 768
    prefix_doc: ""
    prefix_query: "Represent this sentence for searching relevant passages: "

  # 4. GOOGLE GEMMA 300M: Un modelo de lenguaje usado como embedding.
  # Ventaja: Entiende mejor la gramática compleja.
  - name: "embeddinggemma:latest"
    label: "Google Gemma 300M"
    provider: "ollama"
    dimensions: 768
    prefix_doc: "passage: "
    prefix_query: "query: "

  # 5. JINA V3: El modelo de mayor calidad que puede soportar una CPU moderna.
  # Ventaja: Soporta múltiples idiomas y contextos largos de forma nativa.
  - name: "jinaai/jina-embeddings-v3"
    label: "Jina Embeddings v3"
    provider: "fastembed"
    dimensions: 1024
    prefix_doc: ""
    prefix_query: ""

  # 6. PROPUESTA DE ARQUITECTURA: BGE-SMALL-EN-V1.5
  # Razón: Es el modelo más eficiente del mundo en el benchmark MTEB.
  # Consume <100MB de RAM y supera en precisión a modelos 10 veces más grandes.
  - name: "BAAI/bge-small-en-v1.5"
    label: "BGE Small v1.5 (Recomendado)"
    provider: "fastembed"
    dimensions: 512
    prefix_doc: ""
    prefix_query: "Represent this sentence for searching relevant passages: "
```

---

## 3. Arquitectura de Almacenamiento y Restricciones de RAM

Para no exceder los **2.5 GB de RAM**, el sistema implementa una política de **"Carga Bajo Demanda"** y **"Persistencia en Disco"**.

### A. Configuración Maestra de Qdrant
Qdrant es el motor vectorial. Para que no consuma RAM, el desarrollador debe forzar estas variables de entorno en el contenedor o proceso:
1.  **Cuantización Escalar (INT8):** Cognee debe configurar las colecciones para que los vectores se guarden en 8 bits. Esto reduce la precisión en un despreciable 1%, pero libera el 75% de la RAM.
2.  **On-Disk Vectors:** `QDRANT__STORAGE__ON_DISK_VECTORS=true`. Los vectores se leen desde el SSD, no desde la RAM.
3.  **On-Disk Payload:** `QDRANT__STORAGE__ON_DISK_PAYLOAD=true`. El texto original asociado al vector no reside en memoria.
4.  **Optimizer Limit:** `QDRANT__STORAGE__OPTIMIZERS__MEM_LIMIT_MB=256`. Evita que los procesos de indexación saturen la memoria.

### B. Configuración de Kuzu (Grafo)
Se utilizará **Kuzu** como base de datos de grafos. A diferencia de Neo4j, Kuzu es una base de datos *embedded* (similar a SQLite).
*   **Eficiencia:** No requiere un servidor independiente. Se integra como una librería de Python.
*   **Persistencia:** El grafo se guarda en archivos `.db` locales, permitiendo manejar millones de relaciones sin ocupar RAM constante.

---

## 4. El Proceso de Cognificación (Paso a Paso)

El desarrollador debe programar el flujo siguiendo este orden lógico para garantizar la integridad de la "Memoria":

1.  **Ingesta (`.add`):** El sistema recibe el documento y genera un hash. Si el hash ya existe en **SQLite**, el proceso se detiene (ahorro de CPU).
2.  **Fragmentación (Chunking):** El texto se divide en piezas de **800 caracteres** con un solapamiento de **100**. Esto asegura que ninguna entidad (ej. un nombre propio) quede cortada a la mitad.
3.  **Extracción de Entidades (LLM Local):** Se utiliza **`tinyllama:1.1b`** (que ocupa solo ~600MB de RAM). Este modelo lee el chunk y devuelve un JSON con: `[Sujeto, Relación, Objeto]`.
    *   *Ejemplo:* `["Daniel", "usa", "Cognee"]`.
4.  **Poblamiento de Kuzu:** Cognee inserta estos tripletes en el grafo de Kuzu.
5.  **Generación de Embeddings:** El modelo seleccionado en el YAML genera el vector del chunk.
6.  **Poblamiento de Qdrant:** El vector se guarda en Qdrant con el **mismo ID** que el nodo en el grafo. Esta sincronización de IDs es lo que permite la búsqueda híbrida posterior.

---

## 5. Recuperación por Relevancia (Las "Perillas" de Calibración)

Dado que **no hay un LLM externo para redactar**, la "respuesta" es un informe de relevancia. El sistema debe permitir calibrar los siguientes parámetros (las "perillas"):

*   **Umbral de Similitud (`score_threshold`):** Si un chunk tiene una similitud vectorial menor a 0.70, se descarta por "ruido".
*   **Profundidad de Grafo (`graph_depth`):** Al encontrar un resultado relevante, el sistema explora en Kuzu 1 o 2 niveles de conexión para traer información relacionada que no necesariamente contiene las palabras de la pregunta.
*   **Ponderación Híbrida:** Un algoritmo que suma el `vector_score` y el `graph_connectivity_score`.
    *   *Conectividad:* Si un nodo aparece en muchos documentos, su relevancia sube.

---

## 6. Integración de Decisiones Previas (Resumen de Limpieza)

Para que este sistema funcione, el entorno debe haber sido "limpiado" previamente de modelos pesados:
*   **Modelos Eliminados:** `qwen2.5:7b`, `llama3:latest` (pesan >4GB). Su presencia en disco es irrelevante, pero su ejecución mataría el sistema.
*   **Modelos de Extracción:** Solo se permite la ejecución de `tinyllama:1.1b` o `phi3:mini` (si hay margen).
*   **Uso de FastEmbed:** Se prefiere sobre Ollama para embeddings porque utiliza el runtime de **ONNX**, que es significativamente más rápido en CPUs sin GPU dedicada.

---

## 7. Formato de Salida Esperado

Cada consulta al sistema debe devolver un objeto completo para auditoría:

```json
{
  "pregunta_usuario": "¿Cómo se configura la base de datos?",
  "modelo_utilizado": "BGE-Small-v1.5",
  "resultados_vectoriales": [
    {"texto": "...fragmento del manual...", "score": 0.89},
    {"texto": "...otro fragmento...", "score": 0.82}
  ],
  "entidades_relacionadas_grafo": [
    {"nodo_a": "Base de Datos", "relacion": "TIENE_CONFIGURACION", "nodo_b": "Archivo .env"}
  ],
  "relevancia_final": "ALTA (Basada en coincidencia vectorial y 2 conexiones de grafo)"
}
```

Este diseño asegura que cualquier desarrollador pueda montar un sistema de inteligencia documental profesional, extremadamente rápido y que respete los límites de una computadora modesta, convirtiendo la limitación de hardware en una ventaja de optimización.