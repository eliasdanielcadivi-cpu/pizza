---
name: gestor-git
description: Gestiona versiones de código usando herramientas TRON. Usa cuando necesites guardar cambios (checkpoint/save), retroceder commits (volver), o sincronizar con la nube (repositorio remoto).
allowed-tools: Bash(python3 TRON/CORE/despachador.py *)
---

# Gestor Git TRON

Sistema de gestión de versiones seguro y eficiente para proyectos TRON.

## Comandos disponibles

### Guardar cambios
```
python3 TRON/CORE/despachador.py guardar "mensaje descriptivo"
```
Crea un punto de restauración (checkpoint) con el mensaje proporcionado. Verifica automáticamente el tamaño de archivos antes de commit.

### Retroceder cambios (modo seguro)
```
python3 TRON/CORE/despachador.py volver <número_de_pasos>
```
Retrocede commits usando `git revert` (modo no destructivo por defecto). No usa `git reset` para mantener historial intacto.

### Sincronizar con nube
```
python3 TRON/CORE/despachador.py nube
```
Sincroniza repositorio local con remoto (push/pull seguro). Incluye notificación automática a Telegram.

## Filosofía de seguridad

1. **No destructivo**: Exclusivamente `git revert` para deshacer cambios
2. **Verificación automática**: Hook verifica tamaño de archivos antes de commit
3. **Transparencia**: Historial completo preservado, nada se elimina
4. **Notificaciones**: Sincronizaciones notificadas vía Telegram

## Ejemplos de uso

- Guardar implementación nueva: `guardar "Implementada autenticación OAuth2"`
- Retroceder error: `volver 1` (deshace último commit)
- Sincronizar trabajo: `nube` (push + notificación)

## Notas importantes

- Para entender cómo funciona una herramienta, ejecuta: `python3 TRON/CORE/herramientas/nombre_herramienta.py --help`
- No leas el código completo, usa `--help` para ahorrar tokens
- Las operaciones Git son seguras por defecto (revert exclusivo)