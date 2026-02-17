---
name: planificador-tareas
description: Gestiona tareas del proyecto actual basado en TAREAS_PROYECTO.md. Usa para listar, analizar, priorizar y notificar progreso.
---

# Planificador de Tareas TRON

Gestiona el flujo de trabajo del proyecto pizza usando la herramienta nativa del CORE.

## Operaciones de Consola
Para cualquier operación, utiliza la herramienta nativa a través del despachador:

```bash
python3 TRON/CORE/herramientas/planificador_tareas.py [subcomando]
```

### Subcomandos disponibles:
- **listar**: Muestra el estado actual de TAREAS_PROYECTO.md.
- **analizar "tarea"**: Evalúa complejidad y sugiere desgloses.
- **marcar_fase "nombre" X Y**: Actualiza progreso y notifica vía Telegram.
- **informe**: Genera visualización ASCII del progreso total.
- **actualizar**: Sincroniza conteos de subtareas automáticamente.
- **crear_estructura**: Inicializa el archivo de tareas si no existe.

## Protocolo de Gestión
1. **Contexto**: El archivo base es `TAREAS_PROYECTO.md` en la raíz.
2. **Priorización**: Usa `analizar` para etiquetar tareas críticas.
3. **Persistencia**: Tras cambios significativos, usa `despachador.py guardar`.
4. **Notificación**: `marcar_fase` dispara notificaciones proactivas al equipo.

---
*Nota: No intentes leer o replicar la lógica de Python. Confía en las salidas de la herramienta nativa.*
