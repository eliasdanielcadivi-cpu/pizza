# ProyectoPizza - Docker Compose Configuration Analysis

## Overview
This document provides a forensic analysis of the `docker-compose.yml` file for the ProyectoPizza system, detailing all containers, their configurations, environment variables, and operational parameters.

## Network Configuration
- **Network Name**: `pizza_net`
- **Driver**: `bridge`

## Container Details

### 1. PocketBase
- **Container Name**: `pizza_pocketbase`
- **Image**: `ghcr.io/muchobien/pocketbase:latest`
- **Command**: `["serve", "--http=0.0.0.0:8090", "--dev"]` (Runs in development mode)
- **Port Mapping**: `8090:8090` (host:container)
- **Volume Mapping**: `/home/daniel/tron/programas/proyectos_principales/proyecto_pizza/pkd/pb_data:/pb_data` (Persistent data)
- **Environment Variables**:
  - `PB_ENCRYPTION_KEY=${PB_ENCRYPTION_KEY}` (from .env file)
- **Memory Limit**: 150M
- **Restart Policy**: `unless-stopped`
- **Network**: `pizza_net`

### 2. Redis
- **Container Name**: `pizza_redis`
- **Image**: `redis:alpine`
- **Memory Limit**: 64M
- **Restart Policy**: `unless-stopped`
- **Network**: `pizza_net`

### 3. Vector Factory
- **Container Name**: `pizza_vector_factory`
- **Build Context**: `./services/vector-factory`
- **Exposed Port**: `8001` (internal only, not mapped to host)
- **Memory Limit**: 1.2G
- **Restart Policy**: `unless-stopped`
- **Network**: `pizza_net`

### 4. Qdrant
- **Container Name**: `pizza_qdrant`
- **Image**: `qdrant/qdrant:latest`
- **Port Mapping**: `6333:6333` (host:container)
- **Volume Mapping**: `./volumes/qdrant_storage:/qdrant/storage`
- **Environment Variables**:
  - `QDRANT__STORAGE__ON_DISK_VECTORS=true`
  - `QDRANT__STORAGE__ON_DISK_PAYLOAD=true`
  - `QDRANT__STORAGE__OPTIMIZERS__MEM_LIMIT_MB=256`
- **Memory Limit**: 600M
- **Restart Policy**: `unless-stopped`
- **Network**: `pizza_net`

### 5. N8N
- **Container Name**: `pizza_n8n`
- **Build Context**: `./services/n8n-custom`
- **Port Mapping**: `5678:5678` (host:container)
- **Volume Mappings**:
  - `./volumes/n8n_data:/home/node/.n8n`
  - `./services/n8n-custom/scripts:/home/node/scripts`
- **Environment Variables**:
  - `N8N_HOST=${SUBDOMAIN}.${DOMAIN_NAME}`
  - `N8N_PORT=5678`
  - `N8N_PROTOCOL=https`
  - `WEBHOOK_URL=https://${SUBDOMAIN}.${DOMAIN_NAME}/`
  - `GENERIC_TIMEZONE=America/Caracas`
  - `PB_URL=http://pocketbase:8090`
  - `REDIS_HOST=redis`
  - `VECTOR_URL=http://vector-factory:8001/vectorize`
  - `DEEPSEEK_API_KEY=${DEEPSEEK_API_KEY}`
- **Dependencies**: pocketbase, qdrant, vector-factory, redis
- **Memory Limit**: 1.5G
- **Restart Policy**: `unless-stopped`
- **Network**: `pizza_net`

### 6. OBRERO (Node.js Worker for Synchronization)
- **Container Name**: `pizza_obrero`
- **Build Context**: `./services/obrero` (Node.js based)
- **Environment Variables**:
  - `POCKETBASE_URL=http://pocketbase:8090`
  - `VECTOR_FACTORY_URL=http://vector-factory:8001/vectorize`
  - `QDRANT_URL=http://qdrant:6333`
  - `POCKETBASE_ADMIN_EMAIL=admin@pizzaproject.local`
  - `POCKETBASE_ADMIN_PASSWORD=SuperSecurePassword123!`
- **Dependencies**: pocketbase, qdrant, vector-factory
- **Memory Limit**: 256M
- **Restart Policy**: `unless-stopped`
- **Network**: `pizza_net`

## Environment Variables
The following environment variables are referenced from the `.env` file in the project root:

1. `PB_ENCRYPTION_KEY` - Used by PocketBase for data encryption
2. `SUBDOMAIN` - Used in N8N configuration for the host URL
3. `DOMAIN_NAME` - Used in N8N configuration for the host URL
4. `DEEPSEEK_API_KEY` - API key for DeepSeek service, used by N8N
5. `POCKETBASE_ADMIN_EMAIL` - Admin email for PocketBase authentication (for obrero service)
6. `POCKETBASE_ADMIN_PASSWORD` - Admin password for PocketBase authentication (for obrero service)

## Resource Limits
- PocketBase: 150M memory
- Redis: 64M memory
- Vector Factory: 1.2G memory
- Qdrant: 600M memory
- N8N: 1.5G memory
- OBRERO: 256M memory

## Dependencies
The N8N service depends on:
- PocketBase
- Qdrant
- Vector Factory
- Redis

The OBRERO service depends on:
- PocketBase
- Qdrant
- Vector Factory

## Execution Mode
All services use the `unless-stopped` restart policy, ensuring they automatically restart after failures but not when manually stopped.

---
# AI Analysis
**Analysis Date:** 2026-01-19 09:08:49

## Summary
I'll analyze the documentation file you've specified. Let me first read the content of the README-Pizza-Docker.md file to provide you with a comprehensive summary.

I apologize for the error. It seems the file path is outside the current workspace directory. Let me check if the file exists in the parent directory or if there's another way to access it.

I see the issue. The file you want me to analyze is in a parent directory that's not accessible to me. The current workspace is limited to `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza`, but the file `README-Pizza-Docker.md` appears to be in `/home/daniel/tron/programas/ProyectoPizza`.

Let me check if I can see the contents of the parent directory from here:

I apologize for the confusion. Due to security restrictions, I can only access files within the current workspace directory: `/home/daniel/tron/programas/ProyectoPizza/gestion-pizza`. The file you want me to analyze (`README-Pizza-Docker.md`) appears to be in the parent directory, which I don't have access to.

Would you like to:
1. Copy the content of the README-Pizza-Docker.md file and paste it here so I can analyze it?
2. Move the file to the current directory so I can access it?
3. Change the scope of our conversation to the parent directory if that's where the project actually resides?

Please let me know how you'd like to proceed.

---


---
# Análisis de IA
**Fecha del Análisis:** 2026-01-19 09:21:53

## Resumen
I'll analyze the README-Pizza-Docker.md file and provide a structured summary in Spanish as requested.

First, let me read the file to understand its content:

I need to move to the correct directory to access the file. Let me check the current directory structure again and navigate to the right location:

Perfect! I can see the README-Pizza-Docker.md file is indeed in the /home/daniel/tron/programas/ProyectoPizza directory. Let me read it now:

Great! I've successfully accessed and read the README-Pizza-Docker.md file. Now I'll provide you with a structured analysis in Spanish as requested:

## 1. Resumen del Documento

El documento "ProyectoPizza - Docker Compose Configuration Analysis" proporciona un análisis detallado de la configuración de Docker Compose para el sistema ProyectoPizza. Describe seis contenedores principales que conforman la infraestructura: PocketBase, Redis, Vector Factory, Qdrant, N8N y OBRERO. El sistema está organizado en una red Docker llamada "pizza_net" y utiliza políticas de reinicio consistentes para garantizar la disponibilidad del servicio.

## 2. Conceptos Técnicos Clave

- **Docker Compose**: Orquestación de múltiples contenedores Docker en una sola aplicación
- **Redes Docker**: Uso de una red bridge privada ("pizza_net") para comunicación interna
- **Persistencia de datos**: Volumenes montados para mantener datos entre reinicios de contenedores
- **Variables de entorno**: Configuración externa mediante archivo .env
- **Límites de recursos**: Control de memoria asignada a cada contenedor
- **Políticas de reinicio**: Configuración "unless-stopped" para alta disponibilidad
- **Microservicios**: Arquitectura basada en servicios independientes que se comunican entre sí

## 3. Elementos Arquitectónicos

- **PocketBase**: Base de datos NoSQL con interfaz administrativa, expuesta en el puerto 8090
- **Redis**: Almacenamiento en caché y mensajería, usado para operaciones rápidas
- **Vector Factory**: Servicio personalizado para procesamiento de vectores, expuesto internamente en el puerto 8001
- **Qdrant**: Base de datos vectorial para búsquedas semánticas, expuesta en el puerto 6333
- **N8N**: Plataforma de automatización de flujos de trabajo, expuesta en el puerto 5678
- **OBRERO**: Worker encargado de sincronización entre sistemas, construido con Node.js
- **Red interna**: "pizza_net" facilita la comunicación entre servicios sin exponerlos innecesariamente

## 4. Detalles de Implementación

- **Configuración de Qdrant**: Optimizada con almacenamiento en disco tanto para vectores como para payloads, con límite de memoria de 256MB para optimizadores
- **Persistencia de datos**: PocketBase almacena datos en `/pb_data`, Qdrant en `/qdrant/storage`
- **Variables de entorno**: Se utilizan 6 variables principales desde el archivo .env para configuración dinámica
- **Asignación de memoria**: Desde 64M (Redis) hasta 1.5G (N8N), mostrando una planificación cuidadosa de recursos
- **Dependencias entre servicios**: N8N depende de PocketBase, Qdrant, Vector Factory y Redis; OBRERO depende de PocketBase, Qdrant y Vector Factory
- **Modo de desarrollo**: PocketBase configurado explícitamente para funcionar en modo desarrollo

## 5. Ideas Importantes o Recomendaciones

- **Seguridad**: Uso de clave de encriptación para PocketBase y manejo de credenciales a través de variables de entorno
- **Escalabilidad**: Arquitectura modular permite escalar servicios individualmente según necesidades
- **Zona horaria**: Configuración específica para América/Caracas, lo que indica consideración geográfica
- **Integración de IA**: Presencia de DeepSeek API Key sugiere integración con servicios de inteligencia artificial
- **Sincronización de datos**: El servicio OBRERO actúa como worker dedicado a mantener la coherencia entre diferentes sistemas
- **Optimización de recursos**: Configuración específica de límites de memoria para cada servicio según sus necesidades
- **Comunicación interna**: Uso de nombres de servicio dentro de la red Docker para la interacción entre contenedores

---
