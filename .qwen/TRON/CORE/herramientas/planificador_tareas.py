#!/usr/bin/env python3
"""
planificador_tareas - Sistema de gestión de tareas por proyecto para TRON.

Gestiona el archivo TAREAS_PROYECTO.md en la raíz del proyecto, proporcionando
funcionalidades para listar, analizar, priorizar, descomponer tareas y notificar
progreso por fases mediante Telegram.

USO:
    python3 planificador_tareas.py [subcomando] [argumentos...]
    python3 planificador_tareas.py --help

SUCOMANDOS:
    listar                    Lista todas las tareas, subtareas y fases
    analizar [tarea]          Analiza complejidad de una tarea específica
    marcar_fase <fase> <completadas> <total>
                              Marca fase como completada y notifica por Telegram
    informe                   Genera informe de progreso con gráficos ASCII
    actualizar                Recalcula automáticamente conteos de fases
    crear_estructura          Crea archivo TAREAS_PROYECTO.md con estructura inicial

EJEMPLOS:
    python3 planificador_tareas.py listar
    python3 planificador_tareas.py analizar "Implementar sistema de logging"
    python3 planificador_tareas.py marcar_fase "Fase 1: Análisis" 3 5
    python3 planificador_tareas.py informe
    python3 planificador_tareas.py actualizar

INTEGRACIÓN:
    Esta herramienta se integra con despachador.py mediante:
    'python3 TRON/CORE/despachador.py planificar_tareas <subcomando> ...'
"""

import sys
import os
import re
import subprocess
import argparse
from pathlib import Path

# Configuración
ARCHIVO_TAREAS = "TAREAS_PROYECTO.md"
RUTA_DESPACHADOR = "/home/daniel/tron/programas/ProyectoPizza/TRON/CORE/despachador.py"

def obtener_ruta_tareas():
    """Obtiene la ruta absoluta al archivo de tareas del proyecto."""
    # Buscar desde el directorio actual hacia arriba
    current = Path.cwd()
    for parent in [current] + list(current.parents):
        target = parent / ARCHIVO_TAREAS
        if target.exists():
            return target
    # Si no existe, crear en directorio actual
    return current / ARCHIVO_TAREAS

def crear_estructura_inicial():
    """Crea el archivo TAREAS_PROYECTO.md con estructura inicial."""
    ruta_tareas = obtener_ruta_tareas()

    contenido = """# TAREAS: [Nombre del Proyecto]

## Tareas Pendientes
- [ ] Ejemplo tarea 1
- [ ] Ejemplo tarea 2

## Subtareas (Desglose)
### Tarea: Ejemplo tarea 1
- [ ] Análisis de requisitos
- [ ] Diseño
- [ ] Implementación

### Tarea: Ejemplo tarea 2
- [ ] Investigación
- [ ] Prototipo
- [ ] Pruebas

## Fases
1. **Fase 1: Análisis** (0/3 subtareas completadas)
2. **Fase 2: Diseño** (0/2 subtareas completadas)
3. **Fase 3: Implementación** (0/5 subtareas completadas)

## Notas
- Edita este archivo para añadir tus tareas reales
- Usa formato Markdown con listas de tareas
- Las fases se actualizan automáticamente al marcar subtareas como completadas
- Para notificar progreso: `python3 planificador_tareas.py marcar_fase "Fase X" <completadas> <total>`
"""

    with open(ruta_tareas, 'w', encoding='utf-8') as f:
        f.write(contenido)

    return f"✅ Estructura inicial creada en: {ruta_tareas}\n💡 Edita el archivo para añadir tus tareas reales."

def listar_tareas():
    """Lista todas las tareas, subtareas y fases del proyecto."""
    ruta_tareas = obtener_ruta_tareas()

    if not ruta_tareas.exists():
        return f"❌ Archivo {ARCHIVO_TAREAS} no encontrado.\n💡 Usa 'crear_estructura' para crear uno nuevo."

    with open(ruta_tareas, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    output = []
    output.append("📋 TAREAS DEL PROYECTO")
    output.append("=" * 50)

    task_count = 0
    current_section = None

    for line in lines:
        line = line.rstrip()
        if line.startswith('# '):
            output.append(f"\n{line}")
            output.append("=" * 50)
        elif line.startswith('## '):
            current_section = line[3:]
            output.append(f"\n{line}")
            output.append("-" * 40)
        elif line.startswith('### '):
            output.append(f"  {line}")
        elif line.startswith('- [ ] '):
            task_count += 1
            output.append(f"  {task_count:2d}. {line[6:]}")
        elif line.startswith('- [x] '):
            task_count += 1
            output.append(f"  {task_count:2d}. ✅ {line[6:]}")

    output.append(f"\n📊 RESUMEN: {task_count} tareas listadas")
    output.append("💡 Usa 'marcar_fase' para notificar progreso por Telegram")

    return "\n".join(output)

def analizar_complejidad(tarea):
    """Analiza la complejidad de una tarea específica."""
    tarea_lower = tarea.lower()

    complejidad = 0
    palabras_clave = {
        "alta": ["implementar", "sistema", "integrar", "desarrollar", "crear", "construir"],
        "media": ["investigar", "explorar", "optimizar", "refactorizar", "mejorar", "actualizar"],
        "baja": ["documentar", "revisar", "clasificar", "evaluar", "analizar", "probar"]
    }

    for palabra in palabras_clave["alta"]:
        if palabra in tarea_lower:
            complejidad += 3

    for palabra in palabras_clave["media"]:
        if palabra in tarea_lower:
            complejidad += 2

    for palabra in palabras_clave["baja"]:
        if palabra in tarea_lower:
            complejidad += 1

    if complejidad >= 6:
        return f"🔴 ALTA COMPLEJIDAD: {tarea}\n   Sugerencia: Descomponer en 3-5 subtareas específicas"
    elif complejidad >= 3:
        return f"🟡 MEDIA COMPLEJIDAD: {tarea}\n   Sugerencia: Descomponer en 2-3 subtareas"
    else:
        return f"🟢 BAJA COMPLEJIDAD: {tarea}\n   Puede realizarse en una sola sesión"

def marcar_fase(fase, completadas, total):
    """Marca una fase como completada y envía notificación por Telegram."""
    ruta_tareas = obtener_ruta_tareas()

    if not ruta_tareas.exists():
        return f"❌ Archivo {ARCHIVO_TAREAS} no encontrado."

    try:
        completadas_int = int(completadas)
        total_int = int(total)

        if completadas_int < 0 or total_int < 0 or completadas_int > total_int:
            return "❌ Valores inválidos: completadas y total deben ser números positivos, y completadas <= total"
    except ValueError:
        return "❌ Los valores de completadas y total deben ser números enteros"

    with open(ruta_tareas, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    updated = False
    for i, line in enumerate(lines):
        if fase in line and ('**Fase' in line or 'Fase' in line):
            # Buscar patrón (X/Y subtareas completadas)
            new_line = re.sub(r'\((\d+)/(\d+)\)', f'({completadas_int}/{total_int})', line)
            if new_line != line:
                lines[i] = new_line
                updated = True
                break

    if not updated:
        return f"❌ No se encontró la fase: {fase}"

    with open(ruta_tareas, 'w', encoding='utf-8') as f:
        f.writelines(lines)

    # Enviar notificación a Telegram
    mensaje = f"📊 PROGRESO PROYECTO\nFase completada: {fase}\nSubtareas: {completadas_int}/{total_int}"
    try:
        subprocess.run(
            ['python3', RUTA_DESPACHADOR, 'notificar', mensaje],
            check=True,
            capture_output=True
        )
        notificacion = "📨 Notificación enviada a Telegram"
    except subprocess.CalledProcessError as e:
        notificacion = f"⚠️ Error enviando notificación: {e.stderr.decode().strip() if e.stderr else str(e)}"

    return f"✅ Fase actualizada: {fase} ({completadas_int}/{total_int} subtareas)\n{notificacion}"

def generar_informe():
    """Genera informe de progreso con gráficos ASCII."""
    ruta_tareas = obtener_ruta_tareas()

    if not ruta_tareas.exists():
        return f"❌ Archivo {ARCHIVO_TAREAS} no encontrado."

    with open(ruta_tareas, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extraer fases y progreso
    patron = r'(\d+\. \*\*Fase.*?\((\d+)/(\d+)\).*?)\n'
    fases = re.findall(patron, content, re.DOTALL)

    if not fases:
        return "📭 No se encontraron fases definidas en el archivo."

    output = []
    output.append("📈 INFORME DE PROGRESO")
    output.append("=" * 50)

    total_completadas = 0
    total_subtareas = 0

    for fase_text, completadas_str, total_str in fases:
        completadas = int(completadas_str)
        total = int(total_str)
        porcentaje = (completadas / total * 100) if total > 0 else 0
        bar_length = 20
        filled = int(porcentaje / 100 * bar_length)
        bar = '█' * filled + '░' * (bar_length - filled)

        output.append(f"{fase_text}")
        output.append(f"  {bar} {porcentaje:.1f}% ({completadas}/{total})")

        total_completadas += completadas
        total_subtareas += total

    if total_subtareas > 0:
        porcentaje_total = total_completadas / total_subtareas * 100
        output.append(f"\n📊 PROGRESO TOTAL: {porcentaje_total:.1f}% ({total_completadas}/{total_subtareas} subtareas)")

    return "\n".join(output)

def actualizar_conteos():
    """Recalcula automáticamente los contadores de fases basado en subtareas marcadas."""
    ruta_tareas = obtener_ruta_tareas()

    if not ruta_tareas.exists():
        return f"❌ Archivo {ARCHIVO_TAREAS} no encontrado."

    with open(ruta_tareas, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Contar subtareas completadas por fase
    fase_actual = None
    subtareas_por_fase = {}

    for line in lines:
        line = line.strip()
        if line.startswith('## Fases'):
            fase_actual = None
        elif re.match(r'^\d+\. \*\*Fase.*', line):
            fase_actual = line
            subtareas_por_fase[fase_actual] = {'completadas': 0, 'total': 0}
        elif fase_actual and line.startswith('- [x] '):
            subtareas_por_fase[fase_actual]['completadas'] += 1
            subtareas_por_fase[fase_actual]['total'] += 1
        elif fase_actual and line.startswith('- [ ] '):
            subtareas_por_fase[fase_actual]['total'] += 1

    # Actualizar líneas de fases
    for i, line in enumerate(lines):
        for fase, counts in subtareas_por_fase.items():
            if fase in line:
                new_line = re.sub(r'\((\d+)/(\d+)\)', f'({counts["completadas"]}/{counts["total"]})', line)
                lines[i] = new_line

    with open(ruta_tareas, 'w', encoding='utf-8') as f:
        f.writelines(lines)

    return "✅ Conteos de fases actualizados automáticamente"

def main():
    parser = argparse.ArgumentParser(
        description="planificador_tareas - Sistema de gestión de tareas por proyecto TRON",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )

    subparsers = parser.add_subparsers(dest='subcomando', help='Subcomandos disponibles')

    # Subcomando: listar
    parser_listar = subparsers.add_parser('listar', help='Lista todas las tareas, subtareas y fases')

    # Subcomando: analizar
    parser_analizar = subparsers.add_parser('analizar', help='Analiza complejidad de una tarea')
    parser_analizar.add_argument('tarea', help='Tarea a analizar (entre comillas si contiene espacios)')

    # Subcomando: marcar_fase
    parser_marcar = subparsers.add_parser('marcar_fase', help='Marca fase completada y notifica por Telegram')
    parser_marcar.add_argument('fase', help='Nombre de la fase (ej: "Fase 1: Análisis")')
    parser_marcar.add_argument('completadas', help='Número de subtareas completadas')
    parser_marcar.add_argument('total', help='Número total de subtareas en la fase')

    # Subcomando: informe
    parser_informe = subparsers.add_parser('informe', help='Genera informe de progreso')

    # Subcomando: actualizar
    parser_actualizar = subparsers.add_parser('actualizar', help='Recalcula conteos de fases automáticamente')

    # Subcomando: crear_estructura
    parser_crear = subparsers.add_parser('crear_estructura', help='Crea archivo TAREAS_PROYECTO.md inicial')

    args = parser.parse_args()

    if not args.subcomando:
        parser.print_help()
        return

    try:
        if args.subcomando == 'listar':
            print(listar_tareas())
        elif args.subcomando == 'analizar':
            print(analizar_complejidad(args.tarea))
        elif args.subcomando == 'marcar_fase':
            print(marcar_fase(args.fase, args.completadas, args.total))
        elif args.subcomando == 'informe':
            print(generar_informe())
        elif args.subcomando == 'actualizar':
            print(actualizar_conteos())
        elif args.subcomando == 'crear_estructura':
            print(crear_estructura_inicial())
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()