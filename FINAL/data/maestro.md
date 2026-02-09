# Documento Maestro de Prueba

Este documento es un ejemplo de entrada para el proceso de ingesta y cognificación en el laboratorio `FINAL`. Contiene información básica sobre la configuración de un sistema de IA de bajos recursos.

## Configuración de Qdrant
Qdrant se configura para operar con mínima RAM mediante las siguientes directivas:
1.  **Cuantización Escalar (INT8):** Los vectores se almacenan en 8 bits para reducir el uso de memoria.
2.  **On-Disk Vectors:** Los vectores se leen directamente desde el disco (`QDRANT__STORAGE__ON_DISK_VECTORS=true`).
3.  **On-Disk Payload:** Los metadatos se leen desde el disco (`QDRANT__STORAGE__ON_DISK_PAYLOAD=true`).
4.  **Optimizer Limit:** Se limita la memoria de los procesos de optimización (`QDRANT__STORAGE__OPTIMIZERS__MEM_LIMIT_MB=256`).

## Funcionamiento de Cognee
Cognee, como biblioteca, no tiene una configuración de RAM directa, sino que su eficiencia se logra mediante:
1.  **Configuración de Colecciones:** Programa las colecciones de Qdrant para usar `INT8`.
2.  **Procesamiento en Lotes:** Fragmenta documentos grandes para evitar saturar la RAM.

## Uso de Kuzu
Kuzu se utiliza como base de datos de grafos embebida. No requiere un servidor independiente y guarda el grafo en archivos locales (`.db`), contribuyendo a la estrategia de bajos recursos.

## Modelo LLM Local
Para la extracción de entidades se utiliza un LLM local como `tinyllama:1.1b`, que consume aproximadamente 600MB de RAM, manteniendo el sistema privado y eficiente.
