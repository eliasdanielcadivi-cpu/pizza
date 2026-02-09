# Documentación de Configuración de Cognee

Este directorio contiene documentación específica sobre la configuración de Cognee, incluyendo información sobre proveedores de embeddings, LLMs, almacenamiento vectorial y más.

## Estructura del Directorio

```
cognee_config_docs/
├── docs/                           # Documentos descargados
│   ├── setup-configuration/
│   │   ├── overview.md            # Configuración Base (versión limpia en Markdown)
│   │   ├── overview.html          # Configuración Base (versión completa en HTML)
│   │   ├── embedding-providers.md # Proveedores de Embeddings (versión limpia en Markdown)
│   │   ├── embedding-providers.html # Proveedores de Embeddings (versión completa en HTML)
│   │   ├── llm-providers.md       # Proveedores de LLM (Tokenizers) (versión limpia en Markdown)
│   │   ├── llm-providers.html     # Proveedores de LLM (Tokenizers) (versión completa en HTML)
│   │   ├── vector-stores.md       # Almacenamiento Vectorial (Qdrant) (versión limpia en Markdown)
│   │   └── vector-stores.html     # Almacenamiento Vectorial (Qdrant) (versión completa en HTML)
│   └── getting-started/
│       ├── installation.md        # Instalación (versión limpia en Markdown)
│       └── installation.html      # Instalación (versión completa en HTML)
├── script/                        # Scripts para descargar y gestionar la documentación
│   ├── descargar_config_cognee.py # Script para descargar documentación específica
│   └── generar_indice_config_cognee.py # Script para generar índice
├── indice_configuracion.md        # Índice de la documentación descargada
└── README.md                      # Este archivo
```

## Contenido Descargado

La documentación descargada incluye:

1. **Configuración Base** (`setup-configuration/overview.md` y `.html`): Información general sobre la configuración inicial de Cognee.
2. **Proveedores de Embeddings** (`setup-configuration/embedding-providers.md` y `.html`): Detalles sobre los diferentes proveedores de embeddings compatibles con Cognee, incluyendo posibles conflictos o consideraciones especiales.
3. **Proveedores de LLM (Tokenizers)** (`setup-configuration/llm-providers.md` y `.html`): Información sobre los proveedores de modelos de lenguaje grandes y tokenizadores compatibles.
4. **Almacenamiento Vectorial (Qdrant)** (`setup-configuration/vector-stores.md` y `.html`): Configuración y uso de almacenes vectoriales, especialmente Qdrant.
5. **Instalación** (`getting-started/installation.md` y `.html`): Pasos detallados para instalar Cognee, incluyendo posibles banderas ocultas o parámetros adicionales.

## Estrategia de Descarga

El script implementa la "TÁCTICA DE ENGAÑO (THE MD SWITCH)" que consiste en:

1. Tomar una URL base (por ejemplo, `/setup-configuration/overview`)
2. Probar si existe la versión `.md` de esa URL (en este caso `/setup-configuration/overview.md`)
3. Si existe, descargar el archivo `.md` que contiene la documentación limpia y estructurada
4. También descargar la versión HTML para tener acceso a todo el contenido disponible
5. Esto evita descargar contenido con "basura" y asegura obtener la documentación en formato limpio

## Scripts Disponibles

### descargar_config_cognee.py
Script para descargar las páginas específicas de documentación de Cognee relacionadas con configuración. Puedes ejecutarlo con:

```bash
cd script
python3 descargar_config_cognee.py
```

### generar_indice_config_cognee.py
Script para generar un índice de la documentación descargada. Puedes ejecutarlo con:

```bash
cd script
python3 generar_indice_config_cognee.py
```

## Uso

Para actualizar la documentación, simplemente ejecuta el script `descargar_config_cognee.py`. La nueva documentación se descargará en el directorio `docs/` y puedes regenerar el índice con `generar_indice_config_cognee.py`.

## Notas Importantes

- Los scripts incluyen manejo de errores y registran información sobre el proceso de descarga.
- Se respetan tiempos de espera entre solicitudes para evitar sobrecargar el servidor.
- La documentación descargada se mantiene en formato Markdown para facilitar su lectura y procesamiento.