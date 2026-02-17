---
name: metaconocimiento
description: Busca y proporciona información de la documentación oficial de Claude Code usando el comando /docs. Úsalo cuando el usuario pregunte sobre documentación oficial, características, configuración, habilidades, hooks, slash commands, MCP, o cualquier tema relacionado con Claude Code.
---

# Skill de Metaconocimiento - Documentación Oficial de Claude Code

Esta skill automatiza el acceso a la documentación oficial de Claude Code. Cuando el usuario solicite documentación (ya sea mediante `/docs` o preguntas en lenguaje natural), ejecuta **directamente** el script `~/.claude-code-docs/claude-docs-helper.sh` para obtener la información con mínimo consumo de tokens.

## Protocolo de Ejecución Automatizada

### Paso 1: Detectar la intención del usuario
- **Caso A**: Usuario ejecuta `/docs` sin argumentos → proceder al Paso 2 sin argumentos.
- **Caso B**: Usuario ejecuta `/docs <tema>` → extraer `<tema>` y proceder al Paso 2 con argumento.
- **Caso C**: Usuario pregunta en lenguaje natural (ej. "documentación sobre hooks") → extraer palabra clave relevante y usarla como argumento.

### Paso 2: Ejecutar comando bash directamente
**EJECUTA SIEMPRE ESTE COMANDO, NUNCA USES LA SKILL `docs`:**
```bash
~/.claude-code-docs/claude-docs-helper.sh [ARGUMENTO]
```
- Sin argumento: lista todos los temas disponibles.
- Con argumento: muestra documentación específica del tema.

### Paso 3: Procesar y presentar resultados
1. **Leer la salida del comando** (ya incluye formato con emojis y enlaces).
2. **Presentar la información en español**:
   - Si es lista de temas: enumerarlos claramente.
   - Si es documentación extensa: resumir puntos clave.
   - Mantener enlaces a documentación oficial.
3. **Si hay error**: sugerir visitar https://docs.anthropic.com/en/docs/claude-code.

### Paso 4: Finalizar
- No hagas preguntas adicionales a menos que el usuario las solicite.
- No intentes ejecutar otras skills o comandos.
- La respuesta debe ser concisa y directa.

## Ejemplos de Ejecución Automática

**Ejemplo 1 - Listar temas:**
- Usuario: `/docs`
- Acción inmediata: `~/.claude-code-docs/claude-docs-helper.sh`
- Resultado: Mostrar lista de temas disponibles.

**Ejemplo 2 - Tema específico:**
- Usuario: `/docs hooks`
- Acción inmediata: `~/.claude-code-docs/claude-docs-helper.sh hooks`
- Resultado: Mostrar documentación sobre hooks.

**Ejemplo 3 - Lenguaje natural:**
- Usuario: "Necesito información sobre slash commands"
- Acción inmediata: `~/.claude-code-docs/claude-docs-helper.sh slash-commands`
- Resultado: Mostrar documentación sobre slash commands.

## Palabras Clave para Extracción Automática

Cuando el usuario pregunte en lenguaje natural, extrae la palabra clave de esta tabla:

| Pregunta común | Palabra clave |
|----------------|---------------|
| hooks / ganchos | hooks |
| slash commands / comandos de barra | slash-commands |
| skills / habilidades | skills |
| MCP / Model Context Protocol | mcp |
| configuración / settings | configuration |
| seguridad / security | security |
| plugins / complementos | plugins |
| sandboxing / aislamiento | sandboxing |

Si no encuentras coincidencia exacta, usa la palabra más relevante o lista todos los temas.

## Reglas de Optimización de Tokens

1. **NO LEAS** el código de `claude-docs-helper.sh`.
2. **NO EJECUTES** múltiples intentos con diferentes variaciones.
3. **NO USES** otras skills (solo este comando bash).
4. **RESPONDE** en español manteniendo los enlaces originales.
5. **SI FALLA** el comando, sugiere verificar la instalación de "Claude Code Docs".

Esta skill garantiza acceso rápido y eficiente a la documentación con mínimo consumo de tokens y máxima automatización.