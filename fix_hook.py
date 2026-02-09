#!/usr/bin/env python3
import os
import shutil
import sys

def main():
    # Ruta origen del verificador_peso.py real
    origen = "/home/daniel/tron/programas/ProyectoPizza/.claude/TRON/CORE/utilidades/verificador_peso.py"

    # Ruta destino donde el hook lo espera
    destino_dir = "/home/daniel/tron/programas/ProyectoPizza/TRON/CORE/utilidades"
    destino = os.path.join(destino_dir, "verificador_peso.py")

    # Verificar si el archivo origen existe
    if not os.path.exists(origen):
        print(f"Error: Archivo origen no encontrado: {origen}")
        sys.exit(1)

    # Crear directorio destino si no existe
    os.makedirs(destino_dir, exist_ok=True)

    # Copiar archivo
    try:
        shutil.copy2(origen, destino)
        print(f"✓ Archivo copiado de {origen} a {destino}")
        print(f"✓ Hook de verificador_peso.py reparado permanentemente")

        # Verificar que se copió correctamente
        if os.path.exists(destino):
            print(f"✓ Verificación: Archivo destino existe ({os.path.getsize(destino)} bytes)")
        else:
            print("✗ Error: Archivo no se copió correctamente")
            sys.exit(1)

    except Exception as e:
        print(f"✗ Error al copiar archivo: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()