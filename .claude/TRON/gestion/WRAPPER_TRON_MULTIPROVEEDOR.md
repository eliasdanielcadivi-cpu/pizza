# Wrapper TRON Multi-Proveedor: DeepSeek y OpenRouter

## Análisis del Wrapper Actual

### Ubicación y Contenido
```
/usr/bin/tron
└── Script bash que configura entorno para Claude Code con DeepSeek API
```

### Funcionalidad Actual
1. **Carga configuración**: Desde `TRON/tron_config.sh` (solo DEEPSEEK_API_KEY)
2. **Modos soportados**: `claude` (ejecuta claude-code) y `python` (inicia Python/IPython)
3. **Variables configuradas**:
   - `ANTHROPIC_BASE_URL="https://api.deepseek.com/anthropic"`
   - `ANTHROPIC_AUTH_TOKEN="$DEEPSEEK_API_KEY"`
   - `ANTHROPIC_API_KEY="$DEEPSEEK_API_KEY"`
   - Variables de timeout y optimización

### Limitaciones
1. **Solo DeepSeek**: No soporta OpenRouter u otros proveedores
2. **API key única**: Solo usa `DEEPSEEK_API_KEY`
3. **Sin flexibilidad**: No permite alternar entre proveedores sin modificar el script

## Requisitos para Soporte Multi-Proveedor

### Basado en Documentación OpenRouter
Para integrar OpenRouter con Claude Code se requieren:
1. **URL base**: `https://openrouter.ai/api`
2. **Auth token**: API key de OpenRouter
3. **API key vacía**: `ANTHROPIC_API_KEY=""` (importante para evitar conflictos)
4. **Model mapping**: OpenRouter mapea automáticamente "Sonnet", "Opus", "Haiku" a modelos equivalentes

### Variables de Entorno Clave
| Proveedor | ANTHROPIC_BASE_URL | ANTHROPIC_AUTH_TOKEN | ANTHROPIC_API_KEY |
|-----------|-------------------|---------------------|------------------|
| DeepSeek | `https://api.deepseek.com/anthropic` | `$DEEPSEEK_API_KEY` | `$DEEPSEEK_API_KEY` |
| OpenRouter | `https://openrouter.ai/api` | `$OPENROUTER_API_KEY` | `""` (vacío) |

## Propuesta de Implementación

### Opción 1: Wrapper Mejorado con Parámetro `--provider`

#### Estructura del Nuevo Wrapper
```bash
#!/bin/bash
# /usr/bin/tron (versión multi-proveedor)

# Configuración central
TRON_ROOT="/home/daniel/tron/programas/ProyectoPizza/TRON"
CONFIG_FILE="$TRON_ROOT/tron_config.sh"

# Cargar configuración si existe
if [ -f "$CONFIG_FILE" ]; then
    source "$CONFIG_FILE"
else
    echo "Advertencia: Archivo de configuración no encontrado: $CONFIG_FILE"
fi

# Valores por defecto
MODE=""
PROVIDER="${TRON_DEFAULT_PROVIDER:-deepseek}"
VERBOSE=false

# Función de ayuda
show_help() {
    cat << EOF
Uso: tron <modo> [opciones]

Modos:
  claude    Ejecuta Claude Code con el proveedor configurado
  python    Inicia Python/IPython con SDK configurado

Opciones generales:
  --provider <nombre>    Proveedor: deepseek, openrouter, custom (default: deepseek)
  --config <archivo>     Archivo de configuración alternativo
  --verbose, -v          Modo verboso
  --help, -h             Muestra esta ayuda

Proveedores soportados:
  deepseek     Usa DeepSeek API (https://api.deepseek.com/anthropic)
  openrouter   Usa OpenRouter API (https://openrouter.ai/api)
  custom       Usa configuración personalizada (variables deben estar ya configuradas)

Variables de entorno por proveedor:
  deepseek:   DEEPSEEK_API_KEY
  openrouter: OPENROUTER_API_KEY

Ejemplos:
  tron claude --provider deepseek
  tron claude --provider openrouter --verbose
  tron python --provider deepseek
  TRON_PROVIDER=openrouter tron claude

Configuración en $CONFIG_FILE:
  export TRON_DEFAULT_PROVIDER="deepseek"
  export DEEPSEEK_API_KEY="tu-clave-deepseek"
  export OPENROUTER_API_KEY="tu-clave-openrouter"
EOF
    exit 0
}

# Procesar opciones
while [[ $# -gt 0 ]]; do
    case $1 in
        claude|python)
            MODE="$1"
            shift
            ;;
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        --config)
            CONFIG_FILE="$2"
            if [ -f "$CONFIG_FILE" ]; then
                source "$CONFIG_FILE"
            fi
            shift 2
            ;;
        --verbose|-v)
            VERBOSE=true
            shift
            ;;
        --help|-h)
            show_help
            ;;
        *)
            # Argumentos adicionales se pasan al comando final
            break
            ;;
    esac
done

# Validar modo
if [ -z "$MODE" ]; then
    echo "Error: Se requiere un modo (claude o python)"
    show_help
    exit 1
fi

# Configurar entorno según proveedor
configure_provider() {
    local provider="$1"

    if [ "$VERBOSE" = true ]; then
        echo "Configurando proveedor: $provider"
    fi

    case "$provider" in
        deepseek)
            export ANTHROPIC_BASE_URL="https://api.deepseek.com/anthropic"
            export ANTHROPIC_AUTH_TOKEN="${DEEPSEEK_API_KEY}"
            export ANTHROPIC_API_KEY="${DEEPSEEK_API_KEY}"
            export ANTHROPIC_MODEL="deepseek-chat"
            ;;

        openrouter)
            export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
            export ANTHROPIC_AUTH_TOKEN="${OPENROUTER_API_KEY}"
            export ANTHROPIC_API_KEY=""  # CRÍTICO: debe estar vacío para OpenRouter
            export ANTHROPIC_MODEL="sonnet"  # OpenRouter mapea automáticamente
            ;;

        custom)
            # El usuario debe haber configurado las variables manualmente
            if [ "$VERBOSE" = true ]; then
                echo "Modo custom: usando variables de entorno existentes"
            fi
            ;;

        *)
            echo "Error: Proveedor '$provider' no soportado"
            echo "Proveedores válidos: deepseek, openrouter, custom"
            exit 1
            ;;
    esac

    # Variables comunes
    export API_TIMEOUT_MS="${API_TIMEOUT_MS:-600000}"
    export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="${CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC:-1}"

    if [ "$VERBOSE" = true ]; then
        echo "ANTHROPIC_BASE_URL: $ANTHROPIC_BASE_URL"
        echo "ANTHROPIC_MODEL: $ANTHROPIC_MODEL"
    fi
}

# Configurar proveedor
configure_provider "$PROVIDER"

# Ejecutar comando según modo
case "$MODE" in
    claude)
        if [ "$VERBOSE" = true ]; then
            echo "Ejecutando: claude $@"
        fi
        exec claude "$@"
        ;;

    python)
        if [ "$VERBOSE" = true ]; then
            echo "Ejecutando entorno Python con SDK configurado"
        fi
        if command -v ipython &> /dev/null; then
            exec ipython "$@"
        else
            exec python "$@"
        fi
        ;;
esac
```

### Opción 2: Wrappers Separados (Más Simple)

#### `tron-deepseek`
```bash
#!/bin/bash
export ANTHROPIC_BASE_URL="https://api.deepseek.com/anthropic"
export ANTHROPIC_AUTH_TOKEN="$DEEPSEEK_API_KEY"
export ANTHROPIC_API_KEY="$DEEPSEEK_API_KEY"
export ANTHROPIC_MODEL="deepseek-chat"
claude "$@"
```

#### `tron-openrouter`
```bash
#!/bin/bash
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="$OPENROUTER_API_KEY"
export ANTHROPIC_API_KEY=""
export ANTHROPIC_MODEL="sonnet"
claude "$@"
```

## Configuración de `tron_config.sh` Mejorado

```bash
# TRON Configuration - Multi-Provider
# Ubicación: /home/daniel/tron/programas/ProyectoPizza/TRON/tron_config.sh

# Proveedor por defecto (deepseek, openrouter, custom)
export TRON_DEFAULT_PROVIDER="deepseek"

# API Keys (configurar según entorno)
export DEEPSEEK_API_KEY="sk-tu-clave-deepseek-aqui"
export OPENROUTER_API_KEY="sk-tu-clave-openrouter-aqui"

# Configuración común
export API_TIMEOUT_MS="600000"
export ANTHROPIC_SMALL_FAST_MODEL="deepseek-chat"
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1"

# Configuración específica de OpenRouter (opcional)
# Para usar modelos específicos en OpenRouter:
# export ANTHROPIC_DEFAULT_SONNET_MODEL="openai/gpt-5.1-codex-max"
# export ANTHROPIC_DEFAULT_OPUS_MODEL="openai/gpt-5.2-pro"
# export ANTHROPIC_DEFAULT_HAIKU_MODEL="minimax/minimax-m2:exacto"

# Para usar presets de OpenRouter:
# export ANTHROPIC_DEFAULT_SONNET_MODEL="@preset/mi-preset-codigo"
```

## Integración con Proyectos

### Variables de Entorno por Proyecto
Cada proyecto puede sobrescribir configuraciones en su `.env`:

```bash
# .env del proyecto
TRON_DEFAULT_PROVIDER="openrouter"
DEEPSEEK_API_KEY="sk-proyecto-especifico"
OPENROUTER_API_KEY="sk-proyecto-openrouter"
```

### Uso en Scripts de Proyecto
```bash
# Usar proveedor específico
tron claude --provider openrouter -p "Analiza este código"

# Usar proveedor por defecto del proyecto
tron claude

# Scripts pueden forzar proveedor
TRON_PROVIDER=deepseek tron python -c "import anthropic; print(client.models.list())"
```

## Verificación de Configuración

### Script de Verificación
```bash
#!/bin/bash
# verify-tron.sh
echo "=== Verificación de Configuración TRON ==="

# Verificar proveedor actual
PROVIDER="${TRON_DEFAULT_PROVIDER:-deepseek}"
echo "Proveedor por defecto: $PROVIDER"

# Verificar API keys
case "$PROVIDER" in
    deepseek)
        if [ -n "$DEEPSEEK_API_KEY" ]; then
            echo "✓ DEEPSEEK_API_KEY configurada"
        else
            echo "✗ DEEPSEEK_API_KEY no configurada"
        fi
        ;;
    openrouter)
        if [ -n "$OPENROUTER_API_KEY" ]; then
            echo "✓ OPENROUTER_API_KEY configurada"
        else
            echo "✗ OPENROUTER_API_KEY no configurada"
        fi
        ;;
esac

# Verificar variables de entorno
echo "ANTHROPIC_BASE_URL: ${ANTHROPIC_BASE_URL:-no configurada}"
echo "ANTHROPIC_MODEL: ${ANTHROPIC_MODEL:-no configurada}"
```

### Comandos de Prueba
```bash
# Probar DeepSeek
TRON_PROVIDER=deepseek tron claude -p "Hola, ¿qué modelo estás usando?"

# Probar OpenRouter
TRON_PROVIDER=openrouter tron claude -p "Hola, ¿estás usando OpenRouter?"

# Verificar con Python SDK
tron python -c "
import anthropic
import os
print('URL:', os.getenv('ANTHROPIC_BASE_URL'))
print('Model:', os.getenv('ANTHROPIC_MODEL'))
client = anthropic.Anthropic()
print('Cliente creado exitosamente')
"
```

## Migración desde Wrapper Actual

### Pasos para Actualizar
1. **Backup del wrapper actual**:
   ```bash
   sudo cp /usr/bin/tron /usr/bin/tron.backup
   ```

2. **Instalar nuevo wrapper**:
   ```bash
   sudo cp nuevo-tron.sh /usr/bin/tron
   sudo chmod +x /usr/bin/tron
   ```

3. **Actualizar `tron_config.sh`**:
   ```bash
   cp TRON/tron_config.sh TRON/tron_config.sh.backup
   # Editar para añadir OPENROUTER_API_KEY y TRON_DEFAULT_PROVIDER
   ```

4. **Probar ambas configuraciones**:
   ```bash
   tron claude --provider deepseek --help
   tron claude --provider openrouter --help
   ```

### Mantenimiento de Compatibilidad
El nuevo wrapper mantiene compatibilidad con:
- Uso actual: `tron claude` (usa proveedor por defecto)
- Argumentos existentes: Se pasan a `claude` sin cambios
- Configuración actual: Si no se configura OpenRouter, sigue funcionando con DeepSeek

## Consideraciones de Seguridad

### Gestión de API Keys
1. **Separación de keys**: Cada proveedor tiene su propia key
2. **Configuración por proyecto**: Proyectos pueden usar keys diferentes
3. **No hardcodear**: Keys en variables de entorno, no en scripts

### Validación de Configuración
El wrapper debe validar:
1. API key correspondiente al proveedor seleccionado
2. URL base válida para el proveedor
3. Configuración correcta para OpenRouter (API_KEY vacío)

### Logging y Auditoría
```bash
# Opción --verbose muestra configuración
tron claude --provider openrouter --verbose
# Debería mostrar:
# Configurando proveedor: openrouter
# ANTHROPIC_BASE_URL: https://openrouter.ai/api
# ANTHROPIC_MODEL: sonnet
```

## Documentación para Usuarios

### Quick Start
```bash
# 1. Configurar API keys en tron_config.sh
export DEEPSEEK_API_KEY="sk-..."
export OPENROUTER_API_KEY="sk-or-..."

# 2. Usar proveedor por defecto
tron claude

# 3. Especificar proveedor
tron claude --provider openrouter

# 4. Usar en scripts
TRON_PROVIDER=deepsearch tron claude -p "Analiza este archivo"
```

### Ejemplos de Flujos de Trabajo

#### Desarrollo con DeepSeek (Gratuito/Barato)
```bash
# Configurar DeepSeek como predeterminado
export TRON_DEFAULT_PROVIDER="deepseek"
tron claude  # Usa DeepSeek automáticamente
```

#### Producción con OpenRouter (Modelos Avanzados)
```bash
# Usar OpenRouter para tareas complejas
tron claude --provider openrouter --verbose
# OpenRouter puede usar GPT-5.2, Claude Opus 4.5, etc.
```

#### Alternancia Contextual
```bash
# Tareas simples: DeepSeek
tron claude --provider deepseek -p "Corrige este typo"

# Tareas complejas: OpenRouter con modelo avanzado
tron claude --provider openrouter -p "Diseña la arquitectura para un sistema de..."
```

## Conclusión

La implementación multi-proveedor permite:
1. **Flexibilidad**: Elegir el proveedor según necesidades y costo
2. **Compatibilidad**: Mantener funcionamiento actual mientras se añaden opciones
3. **Escalabilidad**: Añadir nuevos proveedores en el futuro (Azure, AWS, etc.)
4. **Optimización de costos**: Usar DeepSeek para tareas simples, OpenRouter para complejas

La **Opción 1 (wrapper mejorado)** es preferible por:
- Una única interfaz para todos los proveedores
- Configuración centralizada en `tron_config.sh`
- Mantenimiento sencillo y extensible
- Compatibilidad con uso existente

Esta implementación convierte a TRON en una plataforma agnóstica al proveedor de LLM, manteniendo la filosofía de "Nativo Primero" mientras expande capacidades.