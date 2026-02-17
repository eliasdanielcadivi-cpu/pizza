# TRON CORE - Sistema de Gestión Nativa

- **Reglas operativas**: Cargadas automáticamente desde `.claude/rules/`.
- **Identidad del sistema**: Para reflexión profunda, lee `TRON/docs/IDENTIDAD_SISTEMA.md`.
- **Skills disponibles**: Claude activa automáticamente las Skills en `.claude/skills/` cuando tu solicitud coincide con sus descripciones.

## Directiva Irrenunciable de Ahorro de Tokens

**EN CASO DE DUDAS SOBRE UNA HERRAMIENTA TRON:**
1. **NUNCA** leas el código completo de la herramienta.
2. **SIEMPRE** ejecuta: `python3 TRON/CORE/herramientas/nombre_herramienta.py --help`
3. Si `--help` no existe o es insuficiente, la Skill `creador-herramientas` guía su mejora.

## Filosofía Operativa

- **Nativo Primero**: Usa exclusivamente herramientas `TRON/CORE/` para operaciones del sistema.
- **Eficiencia Máxima**: Cada herramienta incluye `--help` descriptivo para evitar lectura de código.
- **Seguridad por Defecto**: Operaciones Git usan exclusivamente `git revert` (no destructivo).
- **Inteligencia Externalizada**: La lógica compleja reside en archivos, no en prompts.
