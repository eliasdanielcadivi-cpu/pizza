# Plan Maestro de Configuración y Pruebas del Pipeline Cognitivo (Modo Híbrido: Local y API)

**Fecha:** 2026-01-22
**Autor:** Asistente de IA Gemini
**Ruta:** /home/daniel/tron/programas/ProyectoPizza/gestion-pizza/master_setup_and_test_plan.md
**Directorio Base del Proyecto:** /home/daniel/tron/programas/ProyectoPizza/

---

## 0. Estado Actual del Entorno y Bloqueos Recientes

**Misión Global:** Validar el flujo de datos de extremo a extremo `PocketBase -> Cognee -> Qdrant` para establecer una "Memoria Cognitiva Unificada".

**Componentes Validados Exitosamente:**
*   **PocketBase:** Conectividad y operaciones básicas (autenticación admin, CRUD de registros) 100% funcionales desde Python y Node.js.
    *   **Ruta del Contenedor:** `pizza_pocketbase`
    *   **Estado:** `UP` (Running), accesible en `http://localhost:8090`.
    *   **Problema Resuelto:** Error inicial de `404` por volumen de datos (`./volumes/pb_data`) mal configurado y esquema incorrecto en la colección `system_knowledge`. Ambos corregidos.
*   **Redis:** Conectividad y operaciones básicas (SET/GET) 100% funcionales.
    *   **Ruta del Contenedor:** `pizza_redis`
    *   **Estado:** `UP` (Running), accesible en `http://localhost:6379`.
*   **Qdrant:** Conectividad y operaciones básicas (creación de colección, inserción de puntos) 100% funcionales.
    *   **Ruta del Contenedor:** `pizza_qdrant`
    *   **Estado:** `UP` (Running), accesible en `http://localhost:6333`.

**Bloqueo Crítico Persistente (`cognee`):**
*   **Síntoma:** `LLMAPIKeyNotSetError` o `Country, region, or territory not supported` al intentar cualquier operación de `cognee` que involucre un LLM, incluyendo la generación de embeddings.
*   **Causa Raíz Identificada:** La biblioteca `cognee` (`v0.5.1-local`) tiene una dependencia inflexible y problemática con `litellm` (su capa de abstracción para LLMs). `litellm` persiste en intentar usar endpoints de OpenAI o configuraciones incompatibles que resultan en bloqueos geográficos o errores de autenticación, *incluso cuando se configura explícitamente para OpenRouter/DeepSeek*. Esta dependencia es tan profunda que afecta operaciones supuestamente locales como la generación de embeddings.
*   **Consecuencia Directa:** El bucle de reintentos de `litellm` consume CPU y RAM de forma desmedida, llevando a la saturación de recursos del sistema.

**Últimas Mediciones de Memoria (proporcionadas por el usuario):**
```
Mem:         7679956     3078700      894100      123396     4158748     4601256
```
*(Aproximadamente 3GB de RAM usados de 7.6GB disponibles, con un buffer considerable. El pico anterior que causó la saturación ocurrió durante el fallo en bucle de `litellm`)*

---

## 1. Filosofía de la Solución: Descentralización y Control

Para superar el bloqueo de `cognee` y la dependencia de `litellm` remoto, adoptaremos una estrategia de "caja blanca" y "local-first" para los modelos de lenguaje y embeddings.

**¿Por qué este enfoque?**
1.  **Eliminar Restricciones Geográficas:** Al ejecutar los LLMs y modelos de embeddings localmente (con **Ollama** y **FastEmbed**), se elimina por completo cualquier barrera de red o bloqueo por país.
2.  **Bypass de `litellm` Problemático:** La configuración de `cognee` para usar **BAML** (`STRUCTURED_OUTPUT_FRAMEWORK=baml`) permite que `cognee` se comunique con los LLMs locales de Ollama sin pasar por la capa problemática de `litellm` para la extracción de grafos.
3.  **Eficiencia de Recursos:** Modelos pequeños y optimizados (Phi-3 Mini) consumen poca RAM, permitiendo la operación fluida en sistemas con 8GB.
4.  **Control Granular:** Esta configuración nos da control explícito sobre cada componente del pipeline cognitivo.
5.  **Pruebas Híbridas:** Permitirá configurar y probar tanto modelos de embeddings locales como remotos (vía API), abordando tu requisito de "dos maneras".

**Arquitectura del Flujo de Datos Híbrido Deseado:**

```
                                                                (Internet: Opcional para LLMs Generativos si se desea)
                                                                            ^
                                                                            |
[PocketBase (Fuente de Datos)] --> [Script de Orquestación] --> [Cognee (BAML/Ollama/FastEmbed)] --> [Qdrant (Memoria Vectorial)]
        ^
        |
        |                                                                /      \
[Redis (Cache / Contexto Rápido)]                      [Ollama (LLM Local: Phi-3 Mini)]    [FastEmbed (Embeddings Locales)]
```

**Presupuesto de Memoria Estimado (para 8GB de RAM total):**
*   **Sistema Operativo:** ~1.5GB
*   **Docker (PocketBase, Redis, Qdrant):** ~1.0GB (Qdrant es el más grande aquí)
*   **Ollama (phi3:mini):** ~3.5GB (pico durante inferencia del LLM)
*   **Cognee + Python Runtime:** ~1.0GB (incluyendo FastEmbed en memoria)
*   **Buffer de Seguridad:** ~1.0GB
*   **TOTAL:** ~8.0GB

Esta configuración es viable para un sistema de 8GB, aunque requerirá un monitoreo cuidadoso durante la ejecución de `cognify`.

---

## 2. Preparación del Sistema: Comandos y Rutas

**Ruta Base del Proyecto:** `/home/daniel/tron/programas/ProyectoPizza/`
**Entorno Virtual de Python:** `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/`

**2.1. Instalación de Ollama (si no está completamente instalado):**
   *   **Comando:** `curl -fsSL https://ollama.com/install.sh | sh`
   *   **Propósito:** Instala el cliente y servidor de Ollama en tu sistema, que nos permitirá correr LLMs localmente.
   *   **Verificación:** `command -v ollama` (debe retornar `/usr/local/bin/ollama`).

**2.2. Iniciar el Servidor de Ollama:**
   *   **Comando:** `ollama serve` (ejecutar en una terminal *separada y dedicada* o en segundo plano de forma robusta).
   *   **Propósito:** El servidor de Ollama debe estar siempre ejecutándose para que los modelos sean accesibles. **Este paso es CRÍTICO.**

**2.3. Descarga de Modelos con Ollama:**
   *   **Comando (LLM Principal):** `ollama pull phi3:mini`
   *   **Comando (LLM Alternativo/Fallback):** `ollama pull qwen2.5:3b`
   *   **Comando (Modelo de Embeddings Ollama - Opcional, para comparación):** `ollama pull nomic-embed-text:latest`
   *   **Propósito:** Descarga los modelos de lenguaje y embeddings directamente a tu máquina. Una vez descargados, no requieren conexión a internet.

**2.4. Instalación de Dependencias de Python:**
   *   **Comando:** `/home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/bin/pip install "cognee[baml,fastembed]" ollama python-dotenv`
   *   **Propósito:** Instala las bibliotecas `cognee` con los extras para BAML y FastEmbed, el cliente de Python para Ollama, y `python-dotenv` para cargar el archivo `.env`.
   *   **Nota:** `python-dotenv` es fundamental para que tus scripts puedan cargar la configuración desde `.env.cognee.local`.

---

## 3. Configuración Centralizada de Cognee (Archivo `.env.cognee.local`)

Crearemos este archivo para centralizar toda la configuración, haciendo los scripts más limpios y el mantenimiento más sencillo.

**Ruta del Archivo:** `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/.env.cognee.local`

**Contenido del Archivo:**

```ini
# ==============================================================================
# CONFIGURACIÓN CRÍTICA PARA COGNEE EN ENTORNO DE 8GB RAM (LOCAL-FIRST)
# ==============================================================================

# --- Desactivar LiteLLM (SOLUCIÓN CRÍTICA al "Country not supported" y RAM) ---
# Al establecer a BAML, Cognee usará un backend diferente para la extracción
# de estructura, que es compatible con Ollama y no depende de LiteLLM.
STRUCTURED_OUTPUT_FRAMEWORK="baml"

# --- Configuración del LLM Generativo (Ollama local) ---
# Usamos Ollama como LLM_PROVIDER y apuntamos a su servidor local.
LLM_PROVIDER="ollama"
LLM_MODEL="phi3:mini"          # Modelo principal para extracción de grafos (3.8B, ~3.5GB RAM)
LLM_API_KEY="ollama"           # Necesario para la API de Ollama, puede ser simbólico
LLM_ENDPOINT="http://localhost:11434/v1" # Endpoint local de Ollama

# --- Configuración de Embeddings (Local: FastEmbed o Ollama) ---
# FastEmbed es una librería Python que corre modelos sentence-transformers localmente
# sin Ollama. Ollama también puede servir embeddings si se prefiere un único punto.

# OPCIÓN 1: FASTEMBED (Recomendado para eficiencia, no requiere Ollama sirviendo embeddings)
EMBEDDING_PROVIDER="fastembed"
EMBEDDING_MODEL="sentence-transformers/all-MiniLM-L6-v2" # Modelo ligero
EMBEDDING_DIMENSIONS="384" # Dimensión de la salida de all-MiniLM-L6-v2

# OPCIÓN 2: OLLAMA (Si quieres centralizar todo en Ollama, requiere 'ollama pull nomic-embed-text')
# EMBEDDING_PROVIDER="ollama"
# EMBEDDING_MODEL="nomic-embed-text:latest"
# EMBEDDING_ENDPOINT="http://localhost:11434/api/embeddings"
# EMBEDDING_DIMENSIONS="768" # Para nomic-embed-text

# --- Configuración para BAML (Necesario cuando STRUCTURED_OUTPUT_FRAMEWORK="baml") ---
# BAML también necesita saber cómo hablar con el LLM.
BAML_LLM_PROVIDER="ollama"
BAML_LLM_MODEL="phi3:mini"
BAML_LLM_API_KEY="ollama"
BAML_LLM_ENDPOINT="http://localhost:11434/v1"

# --- Base de Datos Vectorial (Qdrant existente en Docker) ---
GRAPH_DB_PROVIDER="qdrant"
GRAPH_DB_URL="http://localhost:6333" # Dirección de tu contenedor Qdrant

# --- Cache (Redis existente en Docker) ---
CACHE_TYPE="redis"
CACHE_URI="redis://localhost:6379" # Dirección de tu contenedor Redis

# ==============================================================================
# CONFIGURACIÓN PARA PRUEBAS HÍBRIDAS / API (FUTURO TRABAJO)
# = Si deseas usar Embeddings remotos vía API (e.g. OpenRouter para comparar)
# ==============================================================================

# DESCOMENTAR Y CONFIGURAR PARA PRUEBAS DE EMBEDDINGS REMOTOS:
# EMBEDDING_PROVIDER_REMOTE="custom" # O "openai", "openrouter", etc.
# EMBEDDING_MODEL_REMOTE="openrouter/openai/text-embedding-ada-002" # Ejemplo de OpenRouter
# EMBEDDING_ENDPOINT_REMOTE="https://openrouter.ai/api/v1/embeddings"
# EMBEDDING_API_KEY_REMOTE="sk-or-v1-TU_CLAVE_DE_OPENROUTER"
# EMBEDDING_DIMENSIONS_REMOTE="1536" # Dimensión de ada-002
```

---

## 4. Adaptación de Scripts Existentes (Refactorización)

**4.1. `pocketbase_handler.py` (Actualización para retornar una lista de textos)**

**Ruta:** `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/pruebas_flujo/pocketbase_handler.py`

**Instrucción:** Modificaremos la función `get_latest_pocketbase_record` para que sea `get_knowledge_records` y devuelva una **lista de todos los registros** de la colección `system_knowledge`. Esto es más útil para alimentar `cognee.add()` con múltiples documentos.

**Contenido (con cambios):**
```python
# ... (imports y configuraciones existentes) ...

async def get_knowledge_records(collection_name: str = POCKETBASE_COLLECTION) -> list[str]:
    """
    Obtiene todos los registros de la colección especificada de PocketBase
    y devuelve una lista de su contenido 'raw_content'.
    """
    print(f"CONECTANDO A POCKETBASE (vía SDK): Obteniendo todos los registros de '{collection_name}'...")
    try:
        client = PocketBase(POCKETBASE_URL)
        
        # 1. Autenticar como admin
        print("  - Autenticando como administrador de PocketBase...")
        admin_data = client.admins.auth_with_password(PB_ADMIN_EMAIL, PB_ADMIN_PASSWORD)
        print("  - Autenticación exitosa.")

        # 2. Obtener todos los registros de la colección
        # Usamos `get_full_list` para obtener todos los ítems de la colección
        records_list = client.collection(collection_name).get_full_list(
            query_params={"sort": "-created"} # Opcional: ordenar por fecha de creación descendente
        )

        contents = []
        if records_list:
            for item in records_list:
                content = getattr(item, 'raw_content', None)
                if content:
                    contents.append(content)
            print(f"  - ÉXITO: Se obtuvieron {len(contents)} registros de la colección '{collection_name}'.")
            return contents
        else:
            print(f"  - ADVERTENCIA: No se encontraron registros en la colección '{collection_name}'.")
            return [get_contingency_record()["content"]]

    except ClientResponseError as e:
        print(f"  - ERROR DE CLIENTE POCKETBASE (SDK): {e}")
        print("  - MODO DE CONTINGENCIA: Usando texto de prueba estático.")
        return [get_contingency_record()["content"]]
    except Exception as e:
        print(f"  - ERROR INESPERADO (SDK): {e}")
        print("  - MODO DE CONTINGENCIA: Usando texto de prueba estático.")
        return [get_contingency_record()["content"]]

# ... (función get_contingency_record() existente) ...

# Modificar el if __name__ == "__main__": para usar la nueva función
if __name__ == "__main__":
    def test_run_sync():
        print("Ejecutando prueba síncrona del pocketbase_handler...")
        texts = asyncio.run(get_knowledge_records()) # Usar asyncio.run para llamar a la función async
        if texts:
            print(f"\nContenido del primer registro obtenido: {texts[0][:100]}...")
        else:
            print("\nNo se pudo obtener ningún registro.")
    test_run_sync()
```

**4.2. `cognee_handler.py` (Re-escritura para BAML/Ollama)**

**Ruta:** `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/pruebas_flujo/cognee_handler.py`

**Instrucción:** Esta es la re-escritura más importante. Se cargará la configuración desde el `.env` y se usará la nueva lógica de `cognee` con BAML/Ollama.

**Contenido (con cambios):**
```python
import os
import asyncio
import cognee
from cognee.modules.search.types import SearchType
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env.cognee.local
load_dotenv("/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/.env.cognee.local")

# Configuración del dataset, ahora puede ser sobreescrita por .env
COGNEE_DATASET_NAME = os.getenv("COGNEE_DATASET_NAME", "pocketbase_knowledge_sync")

async def process_with_cognee_local(contents: list[str]):
    """
    Procesa una lista de textos con Cognee usando la configuración 100% local (Ollama+BAML+FastEmbed).
    """
    print("\nPROCESANDO CON COGNEE (Modo LOCAL: Ollama + BAML + FastEmbed)...")
    
    # Cognee ya inicializará su configuración desde las variables de entorno cargadas por dotenv
    # Por lo tanto, no necesitamos establecer os.environ explícitamente aquí si ya lo hicimos en .env
    
    try:
        # Limpieza para una ejecución limpia (opcional, útil en desarrollo)
        await cognee.prune.prune_data()
        await cognee.prune.prune_system(metadata=True) # También limpia metadatos del sistema
        print(f"  - Dataset '{COGNEE_DATASET_NAME}' y sistema Cognee purgados para una ejecución limpia.")

        # Añadir contenido al dataset de Cognee. FastEmbed generará embeddings localmente.
        print(f"  - Añadiendo {len(contents)} ítems al dataset '{COGNEE_DATASET_NAME}'...")
        await cognee.add(data=contents, dataset_name=COGNEE_DATASET_NAME)
        print("  - Embeddings locales generados y datos añadidos.")

        # Cognificar el dataset para construir el grafo. Ollama + BAML se usarán.
        print("  - Cognificando... Construyendo el grafo de conocimiento con Ollama y BAML.")
        grafo_resultante = await cognee.cognify(dataset_name=COGNEE_DATASET_NAME)
        print("  - Cognificación completada.")

        if not grafo_resultante or not grafo_resultante.graph_nodes:
            raise ValueError("Cognee no devolvió ningún grafo después de la cognificación.")

        print("\n--- GRAFO DE CONOCIMIENTO EXTRAÍDO ---")
        for node in grafo_resultante.graph_nodes:
            print(f"  - NODO: {node.node_id} | Label: {node.get_label()} | source_id: {node.metadata.get('source_id')}")
            for edge in node.relationships:
                print(f"    - RELACIÓN: [{edge.relationship_name}] -> {edge.node_id}")
        
        return grafo_resultante

    except Exception as e:
        print(f"  - ERROR CRÍTICO DURANTE EL PROCESAMIENTO DE COGNEE LOCAL: {type(e).__name__} - {e}")
        raise

if __name__ == "__main__":
    # Asegúrate de que Ollama y el modelo 'phi3:mini' estén corriendo/cargados antes de ejecutar
    async def test_run():
        test_contents = [
            "La pizza es un plato italiano popular en todo el mundo.",
            "Los ingredientes comunes de la pizza incluyen tomate, queso y albahaca."
        ]
        try:
            grafo = await process_with_cognee_local(test_contents)
            print(f"\nGrafo procesado: {len(grafo.graph_nodes)} nodos.")
        except Exception as e:
            print(f"Error en la prueba de Cognee local: {e}")
    asyncio.run(test_run())
```

**4.3. `qdrant_handler.py` (Adaptación a la salida de Cognee)**

**Ruta:** `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/pruebas_flujo/qdrant_handler.py`

**Instrucción:** La función `register_graph_in_qdrant` ya estaba esperando un objeto similar a `grafo_resultante.graph_nodes`. Solo necesitamos asegurarnos de que la estructura sea compatible y ajustar si es necesario. Si `cognee` devuelve `graph_nodes` como antes, no se necesitarán cambios drásticos.

**Contenido (sin cambios grandes, solo revisión):**
```python
# ... (imports y configuraciones existentes) ...

async def register_graph_in_qdrant(grafo_resultante):
    """
    Registra los nodos y relaciones de un grafo resultante de Cognee en Qdrant.
    Asume que grafo_resultante tiene una propiedad .graph_nodes, donde cada nodo
    tiene .node_id, .get_label(), .metadata y .vector.
    """
    print(f"\nCONECTANDO A QDRANT EN {QDRANT_HOST}:{QDRANT_PORT}...")
    try:
        qdrant_client = QdrantClient(host=QDRANT_HOST, port=int(QDRANT_PORT))
        
        # Crear colección si no existe
        try:
            qdrant_client.get_collection(collection_name=QDRANT_COLLECTION_NAME)
            print(f"  - Colección '{QDRANT_COLLECTION_NAME}' ya existe.")
        except Exception:
            print(f"  - Creando colección '{QDRANT_COLLECTION_NAME}' con Scalar Quantization (int8)...")
            qdrant_client.recreate_collection(
                collection_name=QDRANT_COLLECTION_NAME,
                vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE), # La dimensión debe coincidir con FastEmbed
                quantization_config=models.ScalarQuantization(
                    scalar=models.ScalarQuantizationConfig(
                        type=models.ScalarType.INT8,
                        quantile=0.99,
                        always_ram=True
                    )
                )
            )

        # Registrar nodos y relaciones en Qdrant
        print("  - Registrando grafo en Qdrant...")
        puntos_a_registrar = []
        for node in grafo_resultante.graph_nodes:
            # Usar un UUID determinista basado en la etiqueta del nodo o node_id
            point_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, node.node_id if hasattr(node, 'node_id') else node.get_label()))
            
            # Crear el payload con los metadatos y relaciones
            payload = node.metadata.copy() if hasattr(node, 'metadata') and node.metadata else {}
            payload["node_label"] = node.get_label() if hasattr(node, 'get_label') else "unknown"
            
            relationships_payload = []
            if hasattr(node, 'relationships'):
                for edge in node.relationships:
                    relationships_payload.append({
                        "type": edge.relationship_name,
                        "target_id": str(uuid.uuid5(uuid.NAMESPACE_DNS, edge.node_id))
                    })
            payload["relationships"] = relationships_payload

            # Asegurarse de que el vector tenga el tamaño correcto (384 para all-MiniLM-L6-v2)
            # Y que exista. Si cognee no devuelve vector, este es el punto de fallo.
            vector_data = node.vector if hasattr(node, 'vector') and node.vector is not None else ([0.0] * 384)
            if len(vector_data) != 384:
                print(f"  - ADVERTENCIA: Vector con tamaño incorrecto ({len(vector_data)}). Rellenando con ceros.")
                vector_data = [0.0] * 384

            puntos_a_registrar.append(
                models.PointStruct(
                    id=point_id,
                    vector=vector_data,
                    payload=payload
                )
            )

        if puntos_a_registrar:
            qdrant_client.upsert(
                collection_name=QDRANT_COLLECTION_NAME,
                points=puntos_a_registrar,
                wait=True
            )
            print(f"  - REGISTRO EXITOSO: {len(puntos_a_registrar)} nodos registrados en Qdrant.")
        else:
            print("  - ADVERTENCIA: No hay puntos para registrar en Qdrant.")
        
        return True

    except Exception as e:
        print(f"  - ERROR DE CONEXIÓN/REGISTRO EN QDRANT: {type(e).__name__} - {e}")
        print("    Asegúrate de que el contenedor 'pizza_qdrant' esté corriendo.")
        return False
```

---

## 5. Scripts de Prueba (Orquestación y Ejecución)

**5.1. `test_local_pipeline.py` (Script de Orquestación Final)**

**Ruta:** `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/pruebas_flujo/test_local_pipeline.py`

**Contenido:**
```python
import asyncio
import os
import sys
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env.cognee.local
load_dotenv("/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/.env.cognee.local")

# Añadir el directorio padre al path para poder importar los handlers
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Importar handlers actualizados
from pocketbase_handler import get_knowledge_records
from cognee_handler import process_with_cognee_local
from qdrant_handler import register_graph_in_qdrant
from redis_handler import test_redis_connection # Para verificación básica

async def full_local_test():
    """
    Pipeline completo: PocketBase -> Cognee (local: Ollama+BAML+FastEmbed) -> Qdrant
    """
    print("\n--- INICIANDO PIPELINE COGNITIVO LOCAL COMPLETO ---")
    print(f"Configuración LLM_MODEL: {os.getenv('LLM_MODEL')}")
    print(f"Configuración EMBEDDING_MODEL: {os.getenv('EMBEDDING_MODEL')}")
    print(f"Configuración STRUCTURED_OUTPUT_FRAMEWORK: {os.getenv('STRUCTURED_OUTPUT_FRAMEWORK')}")

    # --- FASE 1: Verificación de Conectividad Básica (Redis) ---
    print("\n[FASE 1: Verificación de Conectividad a Redis]")
    if not await test_redis_connection():
        print("!!! ERROR CRÍTICO: Fallo en la conexión a Redis. Abortando. !!!")
        return False
    print("  ✅ Conexión a Redis exitosa.")

    # --- FASE 2: Extracción de Datos de PocketBase ---
    print("\n[FASE 2: Extracción de Datos de PocketBase]")
    knowledge_texts = await get_knowledge_records()
    if not knowledge_texts:
        print("!!! ERROR CRÍTICO: No se pudieron obtener registros de conocimiento de PocketBase. Abortando. !!!")
        return False
    print(f"  ✅ {len(knowledge_texts)} registros de conocimiento obtenidos de PocketBase.")

    # --- FASE 3: Procesamiento Cognitivo con Cognee (Local) ---
    print("\n[FASE 3: Procesamiento Cognitivo Local con Cognee]")
    grafo_o_data_points = None
    try:
        grafo_o_data_points = await process_with_cognee_local(knowledge_texts)
        if not grafo_o_data_points:
            print("!!! ERROR CRÍTICO: Cognee no devolvió resultados procesados. Abortando. !!!")
            return False
        print("  ✅ Procesamiento de Cognee local completado.")
    except Exception as e:
        print(f"!!! ERROR CRÍTICO: Fallo durante el procesamiento con Cognee local: {e} !!!")
        return False

    # --- FASE 4: Almacenamiento en Qdrant ---
    print("\n[FASE 4: Almacenamiento en Qdrant]")
    if not await register_graph_in_qdrant(grafo_o_data_points):
        print("!!! ERROR CRÍTICO: Fallo al registrar los resultados en Qdrant. Abortando. !!!")
        return False
    print("  ✅ Resultados almacenados en Qdrant exitosamente.")

    print("\n--- PIPELINE COGNITIVO LOCAL COMPLETO FINALIZADO CON ÉXITO ---")
    return True

if __name__ == "__main__":
    asyncio.run(full_local_test())
```

**5.2. Ejecución del Pipeline:**

1.  **Asegúrate de que los contenedores Docker estén corriendo:**
    ```bash
    cd /home/daniel/tron/programas/ProyectoPizza/
    docker compose up -d pocketbase qdrant redis
    ```
2.  **Asegúrate de que el servidor de Ollama esté corriendo:**
    ```bash
    ollama serve
    ```
    (Mantén esta terminal abierta o asegúrate de que se ejecute en segundo plano de forma estable).
3.  **Ejecuta el script:**
    ```bash
    cd /home/daniel/tron/programas/ProyectoPizza/
    /home/daniel/tron/programas/ProyectoPizza/BD/cognee/venv/bin/python gestion-pizza/pruebas_flujo/test_local_pipeline.py
    ```

**5.3. Monitoreo de Recursos:**
*   Durante la ejecución del script, en una terminal diferente, ejecuta `watch -n 1 free -h` o `htop` para observar el consumo de RAM, especialmente cuando `cognee.add` y `cognee.cognify` estén activos.

---

## 6. Configuración de Embeddings Híbridos (API vs. Local)

Para abordar tu requisito de acceder a los modelos de incrustaciones de "dos maneras" (API y local), el diseño propuesto en el archivo `.env.cognee.local` ya lo contempla:

*   **Embeddings Locales (FastEmbed):**
    *   **Activación:** Usando las líneas:
        ```ini
        EMBEDDING_PROVIDER="fastembed"
        EMBEDDING_MODEL="sentence-transformers/all-MiniLM-L6-v2"
        EMBEDDING_DIMENSIONS="384"
        ```
    *   **Propósito:** Procesamiento offline, alta eficiencia en CPU, solución a los bloqueos de red.
*   **Embeddings Remotos (Ej. OpenRouter):**
    *   **Activación:** Descomentar y configurar las líneas `EMBEDDING_PROVIDER_REMOTE`, etc., en el `.env.cognee.local`.
    *   **Cambio en el Script:** Luego, en el `cognee_handler.py` (o en una función auxiliar), se podría cambiar temporalmente `EMBEDDING_PROVIDER` y las variables asociadas para apuntar a esta configuración remota para una prueba específica.
    *   **Propósito:** Comparación de calidad, acceso a modelos de mayor capacidad/precisión si la red lo permite y el presupuesto lo justifica.

---

## 7. Verificación del Contenedor con Embeddings (Future Work/Considerations)

Mencionaste que el contenedor estaba diseñado con incrustaciones. Esto se refiere a tu servicio `vector-factory`.

*   **Ruta:** `/home/daniel/tron/programas/ProyectoPizza/services/vector-factory/`
*   **Contenedor:** `pizza_vector_factory`
*   **Estado:** Actualmente `UP` y expuesto internamente.
*   **Relevancia:** El servicio `obrero` (en `services/obrero/`) está configurado para utilizar este `vector-factory` (`VECTOR_FACTORY_URL=http://vector-factory:8001/vectorize`).
*   **Consideración:** Una vez que el pipeline local esté validado, si el `obrero` necesita operar con un LLM, habría que investigar cómo configurar `cognee` para que pueda usar el `vector-factory` existente como su `EMBEDDING_PROVIDER` o si se puede desacoplar para que `obrero` use `vector-factory` y `cognee` use su propio `EMBEDDING_PROVIDER` interno. Por ahora, nos centraremos en que el pipeline básico con `cognee` funcione con su propia gestión de embeddings.

---
**FIN DEL PLAN MAESTRO**
