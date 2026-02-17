---
name: creador-skills
description: Enseña a crear y optimizar Skills para Claude Code siguiendo la filosofía de bajos tokens de TRON. Úsalo cuando necesites desarrollar nuevas habilidades siguiendo el metaconocimiento del sistema, o cuando el usuario pregunte sobre cómo Claude aprende tareas específicas.
---

# Skill Creador de Skills - Filosofía de Bajos Tokens TRON

Esta skill te enseña a crear Skills para Claude Code siguiendo los principios de **"Nativo Primero"** y **"Eficiencia Máxima"** del sistema TRON. Las Skills son archivos Markdown con metadatos YAML que enseñan a Claude a realizar tareas específicas usando las herramientas del CORE de TRON.

## 📋 Estructura Básica de una Skill

Cada Skill debe ubicarse en `.claude/skills/nombre-skill/SKILL.md` y tener esta estructura:

```yaml
---
name: nombre-skill
description: Descripción clara de lo que hace la skill y cuándo usarla. Claude usa esta descripción para activar la skill automáticamente.
allowed-tools: [Read, Write, Edit]  # Opcional: herramientas que Claude puede usar sin pedir permiso
---

# Título de la Skill

## Instrucciones
Instrucciones paso a paso en español que Claude seguirá cuando la skill esté activa.

## Ejemplos
Ejemplos concretos de uso con respuestas esperadas.

## Referencias
- [Documentación oficial](https://docs.claude.com/en/docs/agents-and-tools/agent-skills)
- Herramientas TRON relevantes
```

## 🚀 Proceso de Creación de una Skill (Filosofía de Bajos Tokens)

1. **Consulta la documentación primero**: Antes de escribir código o crear archivos, consulta la documentación oficial usando la herramienta TRON:
   ```bash
   python3 TRON/CORE/despachador.py docs skills
   ```

2. **Usa `--help` para entender herramientas**: Nunca leas el código completo de las herramientas TRON. Ejecuta:
   ```bash
   python3 TRON/CORE/herramientas/nombre_herramienta.py --help
   ```

3. **Sigue el patrón de Skills existentes**: Examina Skills como `metaconocimiento` o `gestor-git` para entender el estilo TRON.

4. **Crea la estructura de directorios**:
   ```bash
   mkdir -p .claude/skills/nombre-skill
   ```

5. **Escribe `SKILL.md`** con:
   - **Descripción específica**: Incluye palabras clave que los usuarios dirían naturalmente.
   - **Instrucciones en español**: Clara, concisa, con ejemplos.
   - **Referencias a herramientas TRON**: Menciona cómo usar `python3 TRON/CORE/despachador.py`.

6. **Prueba la Skill**: Reinicia Claude Code y haz una pregunta que coincida con la descripción.

## 🔧 Herramientas TRON Relevantes para Crear Skills

- **Consultor de documentación**: `python3 TRON/CORE/despachador.py docs <tema>`
- **Creador de herramientas**: Usa la skill `creador-herramientas` para desarrollar nuevas funcionalidades.
- **Gestor Git**: `python3 TRON/CORE/despachador.py guardar "Skill creada: nombre"`

## 📝 Mejores Prácticas para Descripciones Efectivas

Una buena descripción **debe**:
- **Ser específica**: "Gestiona versiones de código usando herramientas TRON" vs "Ayuda con Git"
- **Incluir palabras clave**: "Skills", "Claude Code", "crear", "desarrollar", "habilidades"
- **Mencionar el contexto de activación**: "Usa cuando el usuario pregunte sobre..."

Ejemplos de descripciones efectivas:
- `description: Crea Skills para Claude Code siguiendo la filosofía de bajos tokens de TRON. Usa cuando el usuario pregunte sobre crear skills, desarrollar habilidades para Claude Code, o necesite guía sobre la estructura de Skills.`
- `description: Busca información de la documentación oficial de Claude Code usando /docs. Usa cuando el usuario pregunte sobre documentación oficial, características, configuración, hooks, slash commands, MCP, o cualquier tema relacionado con Claude Code.`

## 🛠️ Ejemplo: Crear una Skill para Procesar PDFs

```bash
# 1. Consultar documentación sobre Skills
python3 TRON/CORE/despachador.py docs skills

# 2. Crear directorio
mkdir -p .claude/skills/procesador-pdfs

# 3. Crear SKILL.md con estructura YAML + instrucciones
# ... contenido del SKILL.md ...

# 4. Probar la skill reiniciando Claude Code
```

## 🔍 Depuración de Skills

Si una Skill no se activa:
1. **Verifica la descripción**: ¿Incluye palabras clave que el usuario diría?
2. **Revisa la ubicación**: ¿Está en `.claude/skills/nombre-skill/SKILL.md`?
3. **Reinicia Claude Code**: Los cambios requieren reinicio.
4. **Consulta `docs skills`**: Para entender mejor el sistema de Skills.

## 📚 Recursos

- **Documentación oficial**: `python3 TRON/CORE/despachador.py docs skills`
- **Skill de metaconocimiento**: Para consultar documentación de Claude Code
- **Skill de creador-herramientas**: Para desarrollar nuevas herramientas TRON
- **Repositorio de ejemplos**: Skills existentes en `.claude/skills/`

**Regla de Oro TRON**: Antes de crear una Skill, siempre consulta la documentación con `python3 TRON/CORE/despachador.py docs skills`. Esto asegura que sigas los estándares oficiales y maximices la eficiencia de tokens.