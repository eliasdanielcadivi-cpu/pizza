# Protocolo de Arquitectura Híbrida: Project Chimera (v2.4)

> **Warning:** This document contains critical configuration parameters. La mala interpretación de estos valores puede causar un *Kernel Panic* en el nodo maestro.

## 1. Introducción al Sistema / System Overview

El **Project Chimera** es un orquestador de grafos distribuidos diseñado para entornos de *Low-Resource Hardware*. A diferencia de los sistemas monolíticos tradicionales (Legacy Systems), Chimera utiliza una arquitectura de **Micro-Agents**.

The core philosophy relies on "Lazy Evaluation". Esto significa que el sistema no procesa los datos hasta que el *Query* es recibido explícitamente.

### 1.1 Principios de Diseño
*   **Atomicidad:** Cada nodo del grafo debe ser inmutable una vez escrito en LanceDB.
*   **Resilience:** If the `Ollama` service crashes, the `FastEmbed` module must maintain the vector index accessible.
*   **Interoperabilidad:** El sistema debe manejar *inputs* en UTF-8 sin corromper caracteres especiales (ñ, á, ü).

## 2. Configuración del Motor (Engine Setup)

Para desplegar el entorno, se requiere una sincronización precisa entre el *Tokenizer* y el Modelo.

### 2.1 The "Embedding Mismatch" Problem
Un error común es usar un tokenizer de inglés para texto en español.
*   *Incorrecto:* Usar `bert-base-uncased` para procesar "El pingüino voló".
*   *Resultado:* Los tokens `[UNK]` generarán ruido vectorial.
*   *Correcto:* Implementar `BAAI/bge-m3` which supports multilingual dense retrieval natively.

## 3. Implementation Details (Código Fuente)

El siguiente script demuestra cómo inicializar el *Interceptor* de tráfico. Note how the Python code handles the asynchronous loop while logging in Spanish.

``` python
import asyncio
import logging

# Configuración del Logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ChimeraCore")

class VectorBridge:
    """
    Bridge class to connect LanceDB with Kuzu Graph.
    Maneja la transaccionalidad entre ambas bases de datos.
    """
    def __init__(self, dimension: int = 1024):
        self.dim = dimension
        self.buffer = [] # Cola de espera para escrituras

    async def ingest_stream(self, data_stream):
        """
        Procesa el flujo de datos en tiempo real.
        WARNING: High memory consumption if chunk_size > 512.
        """
        for chunk in data_stream:
            # Verificamos si el chunk es válido
            if not chunk.content:
                logger.warning("Chunk vacío detectado, saltando...")
                continue
            
            # Critical: Vectorization happens here
            vector = await self.vectorize(chunk.content)
            self.buffer.append(vector)
            
            if len(self.buffer) >= 10:
                await self.flush_to_disk()

    async def flush_to_disk(self):
        print("Volcando datos al disco duro...")
        # Simulación de I/O blocking
        await asyncio.sleep(0.1)
        self.buffer.clear()
```

## 4. Resolución de Conflictos Semánticos

En la teoría de grafos, enfrentamos el problema de la **Polisemia**.

*   **Caso A:** "El banco estaba cerrado." (Financial Institution).
*   **Caso B:** "Se sentó en el banco." (Furniture).

The `bge-m3` model uses contextual embeddings to differentiate these vectors. However, the LLM (`llama3.2`) must be prompted correctly to extract the relationship "Person -> Sits_on -> Bench" instead of "Person -> Transacts_with -> Bank".

### 4.1 Estrategia de "Reranking"
Si la búsqueda devuelve resultados mixtos, se debe aplicar un filtro de *Cross-Encoder*.
1.  Retrieve top-50 candidates (Fast).
2.  Re-rank using a heavy model (Slow but precise).
3.  Return top-5 to the user.

> **Nota Técnica:** En laptops con 4GB de RAM, el paso de Reranking debe ser omitido. Trust the dense vector score directly.

## 5. Troubleshooting / Solución de Problemas

| Error Code | Descripción | Solución Sugerida |
| :--- | :--- | :--- |
| `OOM_KILLER` | Out of Memory. El sistema operativo mató a Ollama. | Reduce `num_ctx` a 2048 o cierra el navegador. |
| `SHAPE_MISMATCH` | Los vectores tienen dimensión incorrecta (ej. 384 vs 1024). | Borra la carpeta `lancedb_data` y re-ingesta. |
| `HALLUCINATION` | El modelo inventa datos no presentes en el Markdown. | Ajusta la `temperature` a 0.1 en el archivo YAML. |


*End of Document / Fin del Documento*
*Hash: a1b2c3d4 - Confidential*
