# Análisis Arquitectónico y Guía Operativa del Proyecto Pizza

**Fecha de Análisis:** 18 de enero de 2026
**Autor:** Gemini

## 1. Visión General de la Arquitectura

El Proyecto Pizza implementa una arquitectura de microservicios orquestada a través de **Docker Compose**. El sistema está diseñado para ser robusto, modular y mantenible, separando claramente las responsabilidades en diferentes contenedores que se comunican a través de una red interna privada.

La filosofía central es **mantener los datos persistentes en el sistema de archivos del host** (fuera de los contenedores) mientras que **la lógica de la aplicación y los binarios se ejecutan dentro de contenedores efímeros**. Esta es una práctica recomendada que garantiza la seguridad de los datos y facilita las actualizaciones y el mantenimiento de los servicios.

## 2. Desglose de Servicios y Ubicaciones

La totalidad de los servicios principales se gestionan **dentro de contenedores Docker**, según se define en `docker-compose.yml`.

| Servicio | Contenedor Docker | Ubicación | Puertos (Host:Contenedor) | Notas Clave |
| :--- | :--- | :--- | :--- | :--- |
| **PocketBase** | `pizza_pocketbase` | Dentro de Contenedor | `8090:8090` | Actúa como la base de datos relacional principal (Backend as a Service). |
| **Redis** | `pizza_redis` | Dentro de Contenedor | (interno) | Provee una caché en memoria, utilizada principalmente por N8N para mejorar el rendimiento. |
| **Qdrant** | `pizza_qdrant` | Dentro de Contenedor | `6333:6333` | Base de datos vectorial para búsquedas semánticas. |
| **Vector Factory**| `pizza_vector_factory` | Dentro de Contenedor | (interno, expone 8001) | Microservicio para generar embeddings de texto. **No accesible desde el host**. |
| **N8N** | `pizza_n8n` | Dentro de Contenedor | `5678:5678` | Orquestador de flujos de trabajo. Integra lógica de negocio y se comunica con otros servicios. |
| **Obrero** | `pizza_obrero` | Dentro de Contenedor | (interno) | Un trabajador (worker) determinista para tareas de sincronización de datos. |
| **Cognee** | N/A | Biblioteca Python | N/A | **No es un servicio independiente**. Es una biblioteca instalada y utilizada dentro del contenedor de N8N para capacidades específicas. |

## 3. Gestión de Binarios y Datos (Dentro vs. Fuera del Contenedor)

Esta es la distinción más importante de la arquitectura:

- **DENTRO DEL CONTENEDOR (Efímero):**
  - **Binarios de la Aplicación:** Los ejecutables de cada servicio (`pocketbase`, `qdrant`, `redis-server`, el intérprete de `node` para N8N, el de `python` para Vector Factory) residen dentro de sus respectivas imágenes Docker.
  - **Lógica de la Aplicación:** Los scripts y el código fuente de los servicios personalizados (`vector-factory`, `n8n-custom`, `obrero`) se copian en sus imágenes durante el proceso de `build`.
  - **Dependencias:** Todas las bibliotecas (`npm`, `pip`) se instalan dentro de los contenedores.

- **FUERA DEL CONTENEDOR (Persistente):**
  - **Datos de PocketBase:** La base de datos de la aplicación se guarda en `/home/daniel/tron/programas/proyectos_principales/proyecto_pizza/pkd/pb_data` en tu máquina local. Este directorio se "monta" dentro del contenedor de PocketBase. **¡Los datos están seguros aquí!**
  - **Datos de Qdrant:** Los índices y vectores se almacenan en `./volumes/qdrant_storage/`.
  - **Datos y Configuración de N8N:** Los flujos de trabajo, credenciales y configuraciones de N8N se guardan en `./volumes/n8n_data/`.

**¿Por qué esta separación es ideal?**
Puedes destruir, recrear y actualizar los contenedores de los servicios sin miedo a perder un solo dato. Facilita enormemente las copias de seguridad, ya que solo necesitas respaldar los directorios de volúmenes en tu máquina.

## 4. El Servicio de Embeddings: "Vector Factory"

Este es tu motor de inteligencia artificial para la semántica.

- **Ubicación:** Se construye a partir del código en `services/vector-factory/` y se ejecuta en el contenedor `pizza_vector_factory`.
- **Tecnología:** Es una API de FastAPI (Python).
- **Modelos de IA Utilizados:**
  1.  **Embedding Denso (para significado semántico):** `sentence-transformers/all-MiniLM-L6-v2`. Es un modelo ligero, rápido y muy efectivo, una excelente elección para operar en una máquina con recursos controlados.
  2.  **Embedding Disperso (para palabras clave):** `prithivida/Splade_pp_en_v1`. Este modelo (SPLADE) es especialista en identificar la importancia de las palabras clave, lo que permite búsquedas híbridas muy potentes.
- **Funcionamiento:**
    - El servicio carga los dos modelos en memoria una sola vez al iniciarse.
    - Expone un endpoint `POST /vectorize` en el puerto `8001`, pero **solo es accesible para otros contenedores en la red `pizza_net`** (como N8N y Obrero).
    - Recibe texto y devuelve una estructura JSON con los vectores densos y dispersos correspondientes.

## 5. Estrategia de Pruebas y Desarrollo

Tu enfoque actual es el correcto y recomendado profesionalmente.

1.  **Pruebas Unitarias y de Lógica (Fuera del Contenedor):**
    - **Ubicación de Scripts:** `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza/pruebas-pocketbase/` y `/home/daniel/tron/programas/ProyectoPizza/BD/pkb/gestion/`.
    - **Método:** Ejecuta scripts (`node <script.js>`) directamente en tu terminal. Estos scripts se conectan a los puertos que los contenedores exponen al **host** (tu máquina), como PocketBase en `localhost:8090` y Qdrant en `localhost:6333`.
    - **Ventaja:** Es un ciclo de desarrollo extremadamente rápido. Puedes editar un script y ejecutarlo instantáneamente sin tener que reconstruir una imagen de Docker.

2.  **Pruebas de Integración (Dentro del Contenedor):**
    - **Método:** Una vez que un script o una pieza de lógica funciona como se espera en local, se integra en su servicio correspondiente (por ejemplo, un script de sincronización se añade al servicio `obrero`). Luego, se reconstruye la imagen del servicio (`docker-compose build obrero`) y se reinicia el sistema (`docker-compose up -d --force-recreate obrero`).
    - **Propósito:** Esto verifica que el servicio funciona correctamente en su entorno de producción final, interactuando con otros servicios a través de la red interna de Docker (usando sus nombres de servicio, ej: `http://pocketbase:8090`).

## 6. Arranque Automático y Gestión

- **Arranque:** Todos los servicios definidos en `docker-compose.yml` están configurados con `restart: unless-stopped`. Esto significa que se iniciarán automáticamente cuando el demonio de Docker se inicie (por ejemplo, al reiniciar tu máquina) y se reiniciarán solos si fallan, a menos que tú los detengas manualmente.
- **Comando de Inicio:** Para levantar todo el sistema, el comando es `docker-compose up -d` desde el directorio `/home/daniel/tron/programas/ProyectoPizza/`.

## 7. Conclusión e Intención Satisfecha

Tu intención era tener una visión clara y certera de la arquitectura de tu proyecto, y este informe la proporciona.

- **Absoluta Certeza:** Los servicios **se ejecutan en contenedores**, pero los **datos viven fuera**. Los binarios están dentro, seguros y aislados.
- **Qdrant y PocketBase:** Sus binarios están en contenedores, pero sus datos están seguros en los directorios de volúmenes de tu máquina host.
- **Servicios de Incrustaciones:** Se proveen por el contenedor `vector-factory`, usando los modelos `all-MiniLM-L6-v2` y `Splade_pp_en_v1`, y son consumidos internamente por otros servicios.
- **Pruebas:** Tu estrategia de probar desde fuera y luego integrar es la ideal.

Has construido un sistema robusto y bien arquitecturado que sigue las mejores prácticas de desarrollo con contenedores.


---
# AI Analysis
**Analysis Date:** 2026-01-19 09:08:03

## Summary
I'll analyze the documentation file you've specified. Let me first read the content of the LEEME.md file to provide you with a comprehensive summary.

I apologize for the error. It seems the file path is outside the current workspace directory. Let me check if the file exists in the parent directory or if there's another way to access it.

I see the issue. The file you want me to analyze is in a parent directory that's not accessible to me. The current workspace is limited to `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza`, but the file you want analyzed is in `/home/daniel/tron/programas/ProyectoPizza/LEEME.md`.

Unfortunately, I can only access files within the current workspace directory or its subdirectories. The LEEME.md file is in the parent directory, which is outside my allowed access scope.

Would you like to:
1. Copy the content of LEEME.md to a file within the current workspace so I can analyze it?
2. Move the LEEME.md file to the current workspace directory?
3. Provide the content of the file in another way so I can analyze it?

Alternatively, if you'd like me to analyze one of the documentation files that are already in the current workspace (such as `nuevo-plan.md`, `situacion-actual.md`, or `tareas_proyecto.md`), I'd be happy to do that instead.

---


---
# Análisis de IA
**Fecha del Análisis:** 2026-01-19 09:20:41

## Resumen
I'll analyze the LEEME.md file and provide a structured summary in Spanish as requested. Let me first read the content of the file.

I need to read the LEEME.md file first to provide the analysis you requested. Let me try reading it directly.

Perfect! I've successfully read the LEEME.md file. Now I'll provide you with a comprehensive analysis in Spanish, structured according to your requirements:

## 1. Resumen del Documento

El documento "Análisis Arquitectónico y Guía Operativa del Proyecto Pizza" presenta una arquitectura de microservicios basada en Docker Compose que implementa un sistema robusto, modular y mantenible. El proyecto combina tecnologías como PocketBase, Redis, Qdrant, N8N y servicios personalizados para crear una plataforma que separa claramente las responsabilidades entre contenedores efímeros (lógica de aplicación) y datos persistentes (almacenados fuera de los contenedores). La arquitectura está diseñada para facilitar las actualizaciones, el mantenimiento y las copias de seguridad, siguiendo las mejores prácticas de desarrollo con contenedores.

## 2. Conceptos Técnicos Clave

- **Microservicios con Docker Compose**: Arquitectura basada en contenedores Docker que se comunican a través de una red interna privada.
- **Separación de datos y lógica**: Filosofía central que mantiene los datos persistentes en el sistema de archivos del host mientras que la lógica de aplicación se ejecuta en contenedores efímeros.
- **Volúmenes montados**: Mecanismo para persistir datos críticos fuera de los contenedores (PocketBase, Qdrant, N8N).
- **Modelos de embeddings**: Uso de `sentence-transformers/all-MiniLM-L6-v2` (denso) y `prithivida/Splade_pp_en_v1` (disperso) para procesamiento semántico.
- **Red interna de Docker**: Red `pizza_net` que permite la comunicación entre contenedores.
- **API de FastAPI**: Servicio "Vector Factory" que expone endpoints para generación de embeddings.

## 3. Elementos Arquitectónicos

- **PocketBase**: Contenedor `pizza_pocketbase` que actúa como base de datos relacional principal (Backend as a Service) en el puerto 8090.
- **Redis**: Contenedor `pizza_redis` que provee caché en memoria para N8N.
- **Qdrant**: Contenedor `pizza_qdrant` que sirve como base de datos vectorial para búsquedas semánticas en el puerto 6333.
- **Vector Factory**: Contenedor `pizza_vector_factory` con microservicio FastAPI para generación de embeddings (puerto interno 8001).
- **N8N**: Contenedor `pizza_n8n` que actúa como orquestador de flujos de trabajo en el puerto 5678.
- **Obrero**: Contenedor `pizza_obrero` que funciona como trabajador para tareas de sincronización de datos.
- **Cognee**: Biblioteca Python integrada en N8N, no un servicio independiente.

## 4. Detalles de Implementación

- **Configuración de reinicio automático**: Todos los servicios tienen `restart: unless-stopped` para arranque automático tras reinicios del sistema.
- **Montaje de volúmenes**: Datos de PocketBase en `/home/daniel/tron/programas/proyectos_principales/proyecto_pizza/pkd/pb_data`, datos de Qdrant en `./volumes/qdrant_storage/`, y datos de N8N en `./volumes/n8n_data/`.
- **Servicio Vector Factory**: Basado en FastAPI, carga modelos en memoria al inicio y expone endpoint `POST /vectorize` accesible solo internamente.
- **Estrategia de pruebas**: Pruebas unitarias/lógica fuera del contenedor (scripts Node.js que se conectan a puertos expuestos) y pruebas de integración dentro del contenedor.
- **Integración de modelos**: Uso de modelos `all-MiniLM-L6-v2` para embeddings densos y `Splade_pp_en_v1` para embeddings dispersos.

## 5. Ideas Importantes o Recomendaciones

- **Filosofía de persistencia**: Mantener datos fuera de contenedores y lógica dentro, asegurando la seguridad de los datos y facilitando actualizaciones.
- **Facilidad de mantenimiento**: Posibilidad de destruir, recrear y actualizar contenedores sin pérdida de datos.
- **Estrategia de pruebas eficiente**: Ciclo de desarrollo rápido probando fuera del contenedor y luego integrando en el entorno final.
- **Seguridad de datos**: Copias de seguridad simplificadas al solo necesitar respaldar directorios de volúmenes locales.
- **Arquitectura escalable**: Diseño modular que permite añadir o modificar servicios sin afectar la estructura general del sistema.
- **Optimización de recursos**: Elección de modelos ligeros como `all-MiniLM-L6-v2` adecuados para máquinas con recursos controlados.

---
