---
name: creador-herramientas
description: Desarrolla y extiende las capacidades del CORE de TRON creando nuevas herramientas nativas. Úsalo cuando necesites integrar nuevas funcionalidades de bajo nivel o modificar el comportamiento del despachador central.
allowed-tools: Read(TRON/CORE/herramientas/*.py), Read(TRON/CORE/despachador.py), Write(TRON/CORE/herramientas/*.py), Edit(TRON/CORE/despachador.py)
---

# Creador de Herramientas TRON

Guía para desarrollar nuevas herramientas nativas que se integren con el sistema TRON.

## Filosofía de diseño

### 1. Eficiencia de tokens
- Cada herramienta debe tener `--help` descriptivo y completo
- No leer código completo, usar `python3 herramienta.py --help` primero
- Documentación en herramienta, no en prompts extensos

### 2. Integración con despachador
- Todas las herramientas se ejecutan vía `despachador.py`
- Comandos simples y semánticos
- Manejo consistente de argumentos y errores

### 3. Seguridad por defecto
- Operaciones no destructivas
- Validación de entradas
- Manejo elegante de errores

### 4. Descripciones efectivas para Skills
- **Importancia crítica**: Claude usa la descripción para decidir cuándo activar la Skill automáticamente.
- **Incluir palabras clave**: Usa términos que los usuarios dirían naturalmente (ej: "guardar cambios", "investigar tema", "notificar error").
- **Especificar casos de uso**: Clarifica cuándo usar la Skill (ej: "Usa cuando necesites guardar cambios, retroceder commits, o sincronizar con repositorio remoto.").
- **Evitar vaguedad**: En lugar de "Ayuda con documentos", usar "Extrae texto de PDFs, llena formularios, fusiona documentos".
- **Longitud adecuada**: 1-2 oraciones que capturen el propósito y activadores.

## Estructura de herramienta típica

### Archivo Python (`TRON/CORE/herramientas/nueva_herramienta.py`)
```python
#!/usr/bin/env python3
"""
nueva_herramienta - Descripción breve

USO:
    python3 nueva_herramienta.py [opciones] [argumentos]
    python3 nueva_herramienta.py --help

DESCRIPCIÓN:
    Descripción detallada de la funcionalidad, propósito
    y casos de uso de esta herramienta.

OPCIONES:
    --help, -h      Muestra esta ayuda
    --verbose, -v   Modo detallado
    --output FILE   Archivo de salida

EJEMPLOS:
    python3 nueva_herramienta.py --verbose entrada.txt
    python3 nueva_herramienta.py --output resultado.json

INTEGRACIÓN:
    Esta herramienta se integra con despachador.py mediante:
    'python3 TRON/CORE/despachador.py nueva_herramienta ...'
"""

import sys
import argparse

def main():
    parser = argparse.ArgumentParser(
        description="nueva_herramienta - Herramienta TRON",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )

    parser.add_argument('--verbose', '-v', action='store_true', help='Modo detallado')
    parser.add_argument('--output', help='Archivo de salida')
    parser.add_argument('args', nargs='*', help='Argumentos posicionales')

    args = parser.parse_args()

    if not args.args and not args.verbose:
        parser.print_help()
        return

    # Implementación principal aquí
    print(f"nueva_herramienta ejecutándose...")

if __name__ == '__main__':
    main()
```

## Pasos para crear nueva herramienta

### 1. Definir propósito y casos de uso
- ¿Qué problema resuelve?
- ¿Cómo se integrará con TRON?
- ¿Qué comandos necesita?

### 2. Crear esqueleto en `TRON/CORE/herramientas/`
```
TRON/CORE/herramientas/nueva_herramienta.py
```

### 3. Actualizar `despachador.py`
Agregar nuevo comando en la función principal:
```python
elif comando == 'nueva_herramienta':
    # Lógica para llamar a la herramienta
    pass
```

### 4. Crear Skill asociada (opcional)
```
.claude/skills/nueva-herramienta/SKILL.md
```

## Ejemplos de herramientas existentes

### buscador_google_labs.py (EL LABORATORIO)
- Búsqueda web avanzada token-eficiente
- Uso: `python3 despachador.py explorar_avanzado "query"`

### explorador_web.py (EL VIGÍA)
- Destilación de contenido web usando trafilatura
- Uso: `python3 despachador.py procesar_urls '[url1, url2]'`

### gestion_git.py (EL ESCRIBA)
- Gestión avanzada de Git con checkpoint, revert por defecto
- Uso: `python3 despachador.py guardar|volver|nube`

### mensajero_telegram.py (EL MENSAJERO)
- Sistema de notificación proactivo vía Telegram
- Uso: `python3 despachador.py notificar "mensaje"`

## Plantilla de Skill para nueva herramienta

**Nota sobre la descripción**: Este campo es CRÍTICO. Claude lo usa para activar la Skill automáticamente cuando tu solicitud coincide semánticamente.

```yaml
---
name: nombre-herramienta
description: [Descripción efectiva: qué hace + cuándo usarla. Ej: "Gestiona versiones de código. Usa cuando necesites guardar cambios, retroceder commits, o sincronizar con repositorio remoto."]
allowed-tools: Bash(python3 TRON/CORE/despachador.py nombre_herramienta *)
---

# Nombre Herramienta

## Comando
```
python3 TRON/CORE/despachador.py nombre_herramienta [argumentos]
```

## Descripción
[Descripción detallada de funcionalidad, casos de uso, ejemplos]

## Ejemplos
- Ejemplo 1: `nombre_herramienta arg1 arg2`
- Ejemplo 2: `nombre_herramienta --opcion valor`

## Notas
- Para ayuda: `python3 TRON/CORE/herramientas/nombre_herramienta.py --help`
- **Activación automática**: Claude activa esta Skill cuando tu solicitud contiene palabras clave como [palabras clave relevantes]
```

## Verificación

Después de crear herramienta:
1. Probar `--help`: `python3 nueva_herramienta.py --help`
2. Probar integración: `python3 despachador.py nombre_herramienta`
3. Verificar errores y salidas
4. Actualizar documentación si es necesario

## Regla de oro

**Antes de leer código de herramienta existente:**
```
python3 TRON/CORE/herramientas/nombre_existente.py --help
```

Si `--help` no existe o es insuficiente, mejorar la herramienta primero.