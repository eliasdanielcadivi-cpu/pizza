#!/usr/bin/env python3
import subprocess
import sys
import os

# Añadimos la ruta al directorio CORE para poder importar desde 'utilidades'
# Esto hace el script más robusto sin importar desde donde se llame
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utilidades.verificador_peso import verificar_archivos_grandes

def get_git_root():
    """Encuentra la raíz del repositorio git."""
    try:
        root = subprocess.run(["git", "rev-parse", "--show-toplevel"], check=True, capture_output=True, text=True).stdout.strip()
        return root
    except subprocess.CalledProcessError:
        return os.getcwd()

def crear_punto_restauracion(mensaje="Checkpoint TRON"):
    """Graba el estado actual del proyecto."""
    try:
        root = get_git_root()
        # Verificación PREVIA de seguridad
        if verificar_archivos_grandes(limite_mb=99):
            return "❌ ABORTADO: Archivos grandes detectados. El script verificador_peso.py tiene los detalles. No se creó el punto de restauración."

        # Ejecutar desde la raíz para capturar TODO
        subprocess.run(["git", "add", "-A"], check=True, capture_output=True, cwd=root)

        # Verificar si hay cambios antes de commitear para evitar error de commit vacío
        diff = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=root)
        if diff.returncode == 0:
            return "✅ Sistema al día. No hay cambios nuevos que recordar."

        subprocess.run(["git", "commit", "-m", mensaje], check=True, capture_output=True, cwd=root)
        return f"✅ Memoria actualizada: {mensaje}"
    except subprocess.CalledProcessError as e:
        return f"⚠️ Error en git: {e.stderr.decode() if e.stderr else 'Cero cambios'}"

def viajar_al_pasado(pasos=1):
    """
    Retrocede el reloj del código utilizando 'git revert' (siempre seguro).
    Crea commits nuevos que deshacen los cambios de los últimos N pasos.
    """
    try:
        pasos = int(pasos)
        root = get_git_root()
        if pasos <= 0:
            return "❌ El número de pasos debe ser un entero positivo."

        rango = f"HEAD~{pasos}..HEAD"
        subprocess.run(["git", "revert", "--no-edit", rango], check=True, capture_output=True, text=True, cwd=root)
        return f"✅ Tiempo corregido (Revert aplicado a últimos {pasos} pasos). El futuro sigue intacto."

    except subprocess.CalledProcessError as e:
        return f"❌ Error en el viaje temporal: {e.stderr.strip()}"
    except ValueError:
        return "❌ El número de pasos debe ser un entero."

def respaldo_nube():
    """Sincroniza con el repositorio remoto y verifica la verdad del proceso."""
    try:
        root = get_git_root()
        if verificar_archivos_grandes(limite_mb=99):
            return "❌ Fallo en la telemetría a la nube: Se detectaron archivos de >99 MB."

        # Identificar rama
        rama_actual = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], check=True, capture_output=True, text=True, cwd=root).stdout.strip()

        # Push
        subprocess.run(["git", "push", "origin", rama_actual], check=True, capture_output=True, text=True, cwd=root)

        # VERIFICACIÓN DE LA VERDAD: Comprobar si local coincide con el remoto
        subprocess.run(["git", "fetch", "origin"], check=True, capture_output=True, cwd=root)
        status = subprocess.run(["git", "status", "-uno"], check=True, capture_output=True, text=True, cwd=root).stdout

        if "Your branch is up to date with 'origin/" in status:
            return f"🚀 VERIFICADO: Proyecto respaldado en la nube (rama: {rama_actual}) y sincronizado al 100%."
        else:
            return f"⚠️ ATENCIÓN: Push realizado, pero el estado local y remoto difieren. {status.splitlines()[1]}"

    except subprocess.CalledProcessError as e:
        return f"❌ Fallo en la telemetría a la nube: {e.stderr.strip()}"
    except FileNotFoundError:
        return "❌ Git no encontrado."

