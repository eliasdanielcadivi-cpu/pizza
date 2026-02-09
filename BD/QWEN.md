# QWEN.md - Documentación del Sistema de Gestión de Datos

## Estructura del Directorio de Base de Datos (BD/)

```
BD/
├── pkb/                      # PocketBase Implementation
│   ├── binarios/             # Binary files
│   ├── configuracion/        # Configuration files  
│   ├── Documentacion/        # Documentation
│   ├── gestion/              # Management scripts
│   └── manual-personal/      # Personal documentation
├── qdrant/                   # Qdrant Vector Database
│   ├── Documentacion/        # Qdrant documentation
│   │   └── raw/              # Raw documentation files
│   │       └── qdrant-landingtrab/
│   │           └── content/
│   │               └── documentation/
│   │                   ├── concepts/
│   │                   ├── overview/
│   │                   ├── guides/
│   │                   ├── tutorials/
│   │                   ├── examples/
│   │                   ├── frameworks/
│   │                   ├── embeddings/
│   │                   ├── advanced-tutorials/
│   │                   ├── fastembed/
│   │                   └── headless/
│   └── gestion/              # Qdrant management scripts
│       ├── test-qdrant-primitives.js    # Qdrant primitive operations test
│       └── double-truth-sync.js         # PB-Qdrant synchronization script
└── QWEN.md                   # This file - Master documentation index
```

## Nuevo: Integración de Qdrant

### Scripts de Gestión de Qdrant

#### 1. test-qdrant-primitives.js
- **Ubicación**: `BD/qdrant/gestion/test-qdrant-primitives.js`
- **Funcionalidad**:
  - QD_COLL_CREATE: Crear colección `test_knowledge` optimizada para 8GB (on_disk: true)
  - QD_POINT_UPSERT: Insertar punto con vector de prueba y payload con pb_id ficticio
  - QD_SEARCH_PERSPICACIOUS: Realizar búsqueda y validar score > 0 y payload no nulo

#### 2. double-truth-sync.js
- **Ubicación**: `BD/qdrant/gestion/double-truth-sync.js`
- **Funcionalidad**:
  - Crear registro en PocketBase (colección system_knowledge)
  - Obtener ID de PocketBase
  - Insertar vector correspondiente en Qdrant usando ID como ancla
  - Validación de entrelazado entre "Cuerpo" (PB) y "Alma" (Qdrant)

### Documentación de Qdrant
- **Directorio raíz**: `BD/qdrant/Documentacion/raw/qdrant-landingtrab/content/documentation/`
- **Archivos importantes**:
  - `frameworks/cognee.md` - Integración con Cognee
  - `advanced-tutorials/` - Tutoriales avanzados
  - `embeddings/` - Modelos de embeddings
  - `examples/` - Ejemplos prácticos
  - `fastembed/` - Documentación de FastEmbed
  - `guides/` - Guías técnicas
  - `headless/snippets/` - Fragmentos de código

## Logs
- **Directorio de logs**: `./logs/dev/`
- Todos los logs de error deben ir a este directorio de forma automática

## Variables de Entorno Relevantes
- `POCKETBASE_URL` - URL de conexión a PocketBase (por defecto: http://localhost:8090)
- `QDRANT_URL` - URL de conexión a Qdrant (por defecto: http://localhost:6333)
- `PB_ADMIN_EMAIL` - Email de administrador de PocketBase (por defecto: admin@pizzaproject.local)
- `PB_ADMIN_PASSWORD` - Contraseña de administrador de PocketBase (por defecto: SuperSecurePassword123!)

## Carpetas de Gestión
- `BD/pkb/gestion/` - Scripts de gestión de PocketBase
- `BD/qdrant/gestion/` - Scripts de gestión de Qdrant



## DOCUMENTACIÓN DETALLADA
Para el relato completo, detallado y con lujo de ultra recontra detalle de todos los desafíos técnicos encontrados, pruebas realizadas, problemas resueltos y soluciones implementadas durante la integración de Qdrant con PocketBase, consultar: [README detallado de Qdrant](./qdrant/README.md)