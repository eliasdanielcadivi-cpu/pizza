# Sistema de Inicialización de Proyectos TRON - Arquitectura Centralizada

## Filosofía

TRON funciona como un **laboratorio central único** donde residen todas las herramientas, lógica y MCPs. Cada nuevo proyecto (llamado "oficina") es una instancia independiente que:
1. **Mantiene su propia configuración** en `.claude/` (skills, hooks, rules, settings)
2. **Apunta a las herramientas centrales** de TRON mediante rutas absolutas
3. **Personaliza comportamiento** mediante sus archivos de configuración

Esta arquitectura permite que un cambio en el core de TRON afecte a todos los proyectos, mientras cada proyecto mantiene independencia operativa.

## Estructura del Sistema

### Laboratorio TRON (Ubicación Central)
```
/home/daniel/tron/programas/ProyectoPizza/TRON/   # Ruta absoluta ejemplo
├── CORE/                    # Herramientas ejecutables (COMPARTIDAS)
│   ├── herramientas/        # Buscador web, gestión Git, notificaciones, etc.
│   ├── utilidades/         # Verificador de peso, scripts auxiliares
│   ├── comandos/           # Ejemplos de comandos
│   └── despachador.py      # Orquestador central
├── docs/                   # Documentación del sistema
├── gestion/               # Gestión del laboratorio
├── resultados/            # Salidas del sistema (puede ser compartido o por proyecto)
├── tron                   # Wrapper para configuración de entorno
└── tron_config.sh         # Configuración de API keys
```

### Proyecto Cliente (Oficina)
```
/ruta/nuevo_proyecto/       # Cualquier ubicación
├── .claude/               # Configuración específica del proyecto
│   ├── CLAUDE.md          # Puntero a reglas operativas
│   ├── settings.json      # Permisos y hooks (apunta a rutas absolutas)
│   ├── rules/             # Reglas operativas
│   └── skills/            # Skills personalizadas
├── src/                   # Código del proyecto
├── TAREAS_PROYECTO.md     # Tareas específicas (opcional)
└── .env                   # Variables de entorno del proyecto
```

## Elementos a Configurar en un Nuevo Proyecto

### 1. Directorio .claude con Configuración

**Crear estructura base:**
```bash
mkdir -p .claude/{rules,skills}
```

### 2. Archivos de Configuración Base

#### `.claude/CLAUDE.md` (Plantilla mínima)
```markdown
# TRON CORE - Sistema de Gestión Nativa

- **Reglas operativas**: Cargadas automáticamente desde `.claude/rules/`.
- **Identidad del sistema**: Para reflexión profunda, lee `TRON/docs/IDENTIDAD_SISTEMA.md`.
- **Skills disponibles**: Claude activa automáticamente las Skills en `.claude/skills/`.

## Directiva Irrenunciable de Ahorro de Tokens

**EN CASO DE DUDAS SOBRE UNA HERRAMIENTA TRON:**
1. **NUNCA** leas el código completo de la herramienta.
2. **SIEMPRE** ejecuta: `python3 /home/daniel/tron/programas/ProyectoPizza/TRON/CORE/herramientas/nombre_herramienta.py --help`
3. Si `--help` no existe o es insuficiente, contacta al administrador del laboratorio TRON.

## Filosofía Operativa

- **Nativo Primero**: Usa exclusivamente herramientas TRON para operaciones del sistema.
- **Eficiencia Máxima**: Cada herramienta incluye `--help` descriptivo para evitar lectura de código.
- **Seguridad por Defecto**: Operaciones Git usan exclusivamente `git revert` (no destructivo).
- **Inteligencia Externalizada**: La lógica compleja reside en archivos, no en prompts.
```

#### `.claude/settings.json` (Con rutas absolutas)
```json
{
  "permissions": {
    "allow": [
      "Bash(python3 /home/daniel/tron/programas/ProyectoPizza/TRON/CORE/despachador.py *)",
      "Read(/home/daniel/tron/programas/ProyectoPizza/TRON/resultados/web/explorador_web_resultados.json)"
    ],
    "deny": [
      "WebSearch",
      "WebFetch"
    ]
  },
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 /home/daniel/tron/programas/ProyectoPizza/TRON/CORE/utilidades/verificador_peso.py"
          }
        ]
      }
    ]
  }
}
```

#### `.claude/settings.local.json` (Opcional, configuración local)
```json
{
  "permissions": {
    "allow": [
      "Bash(python3:*)",
      "Skill(docs)"
    ]
  }
}
```

### 3. Reglas Operativas

#### `.claude/rules/protocolos_tron.md`
Copiar desde el laboratorio TRON pero actualizar todas las rutas relativas a absolutas:

**Transformación de rutas:**
- `python3 TRON/CORE/despachador.py` → `python3 /home/daniel/tron/programas/ProyectoPizza/TRON/CORE/despachador.py`
- `python3 TRON/CORE/herramientas/nombre.py` → `python3 /home/daniel/tron/programas/ProyectoPizza/TRON/CORE/herramientas/nombre.py`
- `Read(TRON/resultados/...)` → `Read(/home/daniel/tron/programas/ProyectoPizza/TRON/resultados/...)`

### 4. Skills Universales (Actualizadas con Rutas Absolutas)

Cada skill debe actualizarse para usar rutas absolutas a las herramientas TRON:

#### Ejemplo: `.claude/skills/gestor-git/SKILL.md`
```yaml
---
name: gestor-git
description: Gestiona versiones de código usando herramientas TRON. Usa cuando necesites guardar cambios, retroceder commits, o sincronizar con repositorio remoto. Incluye comandos: guardar, volver, nube.
allowed-tools: Bash(python3 /home/daniel/tron/programas/ProyectoPizza/TRON/CORE/despachador.py *)
---
```

**Skills esenciales a configurar:**
1. `explorador-web` - Búsqueda web avanzada
2. `gestor-git` - Gestión Git segura
3. `notificador` - Notificaciones Telegram
4. `procesador-urls` - Extracción de contenido web
5. `metaconocimiento` - Acceso a documentación Claude Code

## Skill Especial: Planificador de Tareas por Proyecto

### Problema
La skill original `planificador-tareas` lee `TRON/gestion/TODO_SISTEMA_CENTRALIZADO.md`, acoplándose al laboratorio.

### Solución
Crear una versión modificada que gestione tareas específicas del proyecto:

#### `.claude/skills/planificador-tareas/SKILL.md` (Modificada)
```yaml
---
name: planificador-tareas
description: Gestiona tareas del proyecto actual basado en TAREAS_PROYECTO.md. Usa cuando necesites listar, analizar, priorizar, o descomponer tareas del proyecto.
allowed-tools: Read(TAREAS_PROYECTO.md), Bash(python3 *)
---
```

#### Archivo de tareas del proyecto: `TAREAS_PROYECTO.md`
```markdown
# TAREAS: [Nombre del Proyecto]

## Tareas Pendientes
- [ ] Investigar tecnologías para implementar X
- [ ] Diseñar arquitectura del sistema Y
- [ ] Implementar módulo principal Z

## Subtareas (Desglose)
### Tarea: Implementar módulo principal Z
- [ ] Análisis de requisitos
- [ ] Diseño de componentes
- [ ] Implementación core
- [ ] Pruebas unitarias
- [ ] Documentación

## Fases
1. **Fase 1: Análisis** (0/3 subtareas completadas)
2. **Fase 2: Diseño** (0/2 subtareas completadas)
3. **Fase 3: Implementación** (0/5 subtareas completadas)
```

#### Funcionalidades de la skill modificada:
1. **Listar tareas** con estado de progreso
2. **Marcar subtareas completadas** con notificación automática a Telegram
3. **Analizar complejidad** y sugerir descomposición
4. **Generar informes** de progreso por fases
5. **Notificaciones descriptivas** al completar cada fase

## Configuración del Wrapper `tron` para Múltiples Proveedores

El wrapper `/usr/bin/tron` actual puede modificarse para soportar alternancia entre DeepSeek y OpenRouter:

### Opción Recomendada: Wrapper Configurable
```bash
#!/bin/bash
# /usr/bin/tron (versión mejorada)

CONFIG_FILE="/home/daniel/tron/programas/ProyectoPizza/TRON/tron_config.sh"
if [ -f "$CONFIG_FILE" ]; then
    source "$CONFIG_FILE"
fi

# Configuración por defecto
PROVIDER="${TRON_PROVIDER:-deepseek}"  # deepseek, openrouter, o custom
API_KEY_VAR="${PROVIDER^^}_API_KEY"     # Ej: DEEPSEEK_API_KEY, OPENROUTER_API_KEY

usage() {
    echo "Uso: tron <modo> [opciones]"
    echo "Modos: claude, python"
    echo "Opciones:"
    echo "  --provider deepseek|openrouter|custom"
    echo "  --help"
    exit 1
}

# Procesar opciones
while [[ $# -gt 0 ]]; do
    case $1 in
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        --help)
            usage
            ;;
        *)
            break
            ;;
    esac
done

# Configurar variables según proveedor
case "$PROVIDER" in
    deepseek)
        export ANTHROPIC_BASE_URL="https://api.deepseek.com/anthropic"
        export ANTHROPIC_AUTH_TOKEN="${DEEPSEEK_API_KEY}"
        export ANTHROPIC_API_KEY="${DEEPSEEK_API_KEY}"
        ;;
    openrouter)
        export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
        export ANTHROPIC_AUTH_TOKEN="${OPENROUTER_API_KEY}"
        export ANTHROPIC_API_KEY=""  # Vacío para OpenRouter
        ;;
    custom)
        # Variables deben estar configuradas externamente
        ;;
    *)
        echo "Error: Proveedor '$PROVIDER' no soportado"
        exit 1
        ;;
esac

# Resto del wrapper original...
```

### Configuración en `tron_config.sh`
```bash
# Proveedor por defecto
export TRON_PROVIDER="deepseek"

# API Keys (configurar según entorno)
export DEEPSEEK_API_KEY="sk-tu-clave-deepseek"
export OPENROUTER_API_KEY="sk-tu-clave-openrouter"

# Otras configuraciones
export API_TIMEOUT_MS="600000"
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1"
```

## Proceso de Inicialización Paso a Paso

### Paso 1: Crear estructura del proyecto
```bash
mkdir nuevo_proyecto
cd nuevo_proyecto
mkdir -p .claude/{rules,skills}
```

### Paso 2: Configurar .claude con rutas absolutas
Crear los archivos de configuración como se describió anteriormente, ajustando las rutas absolutas a la ubicación real del laboratorio TRON.

### Paso 3: Instalar skills universales
Para cada skill esencial:
1. Crear directorio: `mkdir -p .claude/skills/nombre-skill`
2. Crear `SKILL.md` con rutas absolutas
3. Probar activación con prompts relevantes

### Paso 4: Configurar skill planificador-tareas (opcional)
```bash
mkdir -p .claude/skills/planificador-tareas
# Crear SKILL.md modificada
touch TAREAS_PROYECTO.md
# Poblar con tareas iniciales
```

### Paso 5: Configurar variables de entorno del proyecto
```bash
# .env del proyecto
echo "DEEPSEEK_API_KEY=sk-tu-clave-aqui" >> .env
echo "TELEGRAM_BOT_TOKEN=tu-bot-token" >> .env
echo "TELEGRAM_CHAT_ID=tu-chat-id" >> .env
```

### Paso 6: Probar integración
```bash
# Probar que Claude puede acceder a herramientas TRON
claude  # Iniciar Claude Code en el proyecto
# Ejecutar: "Investiga sobre Python usando TRON"
# Debería activar skill explorador-web y funcionar
```

## Mantenimiento y Actualizaciones

### Actualizar Herramientas TRON
Cuando se actualicen herramientas en el laboratorio:
1. Todos los proyectos obtienen automáticamente las mejoras
2. No se requiere acción en los proyectos (excepto si hay cambios de API)
3. Verificar compatibilidad con configuraciones existentes

### Actualizar Configuraciones de Proyecto
Si se añaden nuevas skills o reglas al laboratorio:
1. Opcional: Los proyectos pueden adoptarlas creando sus propias versiones
2. Mantener consistencia con rutas absolutas
3. Documentar cambios en el laboratorio TRON

### Backup y Migración
Para migrar un proyecto a otra máquina:
1. Copiar estructura del proyecto (sin herramientas TRON)
2. Asegurar que el laboratorio TRON exista en la nueva ubicación
3. Actualizar rutas absolutas en `.claude/`
4. Reconfigurar API keys y variables de entorno

## Consideraciones de Seguridad

1. **API Keys**: Cada proyecto debe gestionar sus propias keys en `.env`
2. **Permisos**: `settings.json` controla qué herramientas puede ejecutar Claude
3. **Hooks**: El verificador de peso previene commits de archivos grandes
4. **Aislamiento**: Los proyectos no pueden modificar el laboratorio TRON

## Plantillas Disponibles

El laboratorio TRON debe incluir plantillas en `TRON/plantillas/`:
- `plantilla-claude-md.md` - CLAUDE.md base
- `plantilla-settings.json` - settings.json con marcadores para rutas
- `plantilla-skill-*.md` - Skills universales con rutas parametrizadas

## Conclusión

Esta arquitectura centralizada maximiza la reutilización de código mientras mantiene la independencia de proyectos. El laboratorio TRON evoluciona como una plataforma compartida, mientras cada proyecto se enfoca en su dominio específico con configuración personalizada. Las rutas absolutas aseguran que las herramientas siempre apunten a la versión más reciente del core, facilitando mantenimiento y actualizaciones.