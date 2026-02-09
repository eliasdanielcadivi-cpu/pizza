import os
import shutil
import subprocess
import sys
from pathlib import Path

# --- CONFIGURACIÓN ---
BASE_DIR = Path(__file__).parent.absolute()
ARCHIVE_NAME = "ollama-linux-amd64.tar.zst"
ARCHIVE_PATH = BASE_DIR / ARCHIVE_NAME

# Directorios de destino encapsulados
BIN_DIR = BASE_DIR / "bin"
LIB_DIR = BASE_DIR / "lib"
MODELS_DIR = BASE_DIR / "models"
TEMP_DIR = BASE_DIR / "ollama_temp_install"

def print_status(msg):
    print(f"✅ {msg}")

def print_error(msg):
    print(f"❌ ERROR: {msg}")
    sys.exit(1)

def check_prerequisites():
    """Verifica si zstd está instalado."""
    if not shutil.which("zstd"):
        print_error("La herramienta 'zstd' no se encuentra. Instálala con: sudo apt-get install zstd")
    
    if not ARCHIVE_PATH.exists():
        print_error(f"No se encontró el archivo {ARCHIVE_NAME} en {BASE_DIR}")

def extract_archive():
    """Descomprime y extrae el archivo .tar.zst."""
    print_status("Descomprimiendo archivo (esto puede tardar un momento)...")
    
    # Crear directorio temporal limpio
    if TEMP_DIR.exists():
        shutil.rmtree(TEMP_DIR)
    TEMP_DIR.mkdir()

    tar_path = TEMP_DIR / "ollama.tar"

    try:
        # 1. Descomprimir .zst -> .tar
        subprocess.run(["zstd", "-d", str(ARCHIVE_PATH), "-o", str(tar_path)], check=True)
        
        # 2. Extraer .tar
        subprocess.run(["tar", "-xf", str(tar_path), "-C", str(TEMP_DIR)], check=True)
        
    except subprocess.CalledProcessError as e:
        print_error(f"Fallo durante la extracción: {e}")

def install_files():
    """Mueve los archivos a su ubicación final encapsulada."""
    print_status("Instalando archivos en FINAL/bin y FINAL/lib...")

    # Crear directorios de destino si no existen
    BIN_DIR.mkdir(exist_ok=True)
    LIB_DIR.mkdir(exist_ok=True)

    # Mover binario
    source_bin = TEMP_DIR / "bin" / "ollama"
    dest_bin = BIN_DIR / "ollama"
    
    if source_bin.exists():
        if dest_bin.exists():
            dest_bin.unlink() # Borrar anterior si existe
        shutil.move(str(source_bin), str(dest_bin))
        # Hacer ejecutable
        dest_bin.chmod(0o755)
    else:
        print_error("No se encontró el binario 'ollama' en el archivo extraído.")

    # Mover librerías (si existen, usualmente lib/ollama)
    source_lib = TEMP_DIR / "lib" / "ollama"
    dest_lib = LIB_DIR / "ollama"

    if source_lib.exists():
        if dest_lib.exists():
            shutil.rmtree(dest_lib)
        shutil.move(str(source_lib), str(dest_lib))
    
    print_status(f"Binario instalado en: {dest_bin}")
    print_status(f"Librerías instaladas en: {dest_lib}")

def create_launcher():
    """Crea un script bash para ejecutar Ollama con la configuración local."""
    launcher_path = BASE_DIR / "iniciar_ollama.sh"
    
    # Configuración para que use FINAL/models y las librerías locales
    script_content = f"""#!/bin/bash
# Script de arranque encapsulado para ProyectoPizza/FINAL

# Obtener la ruta absoluta donde reside este script
SCRIPT_DIR="$( cd "$( dirname "${{BASH_SOURCE[0]}}" )" &> /dev/null && pwd )"

# --- VARIABLES DE ENTORNO ENCAPSULADAS ---

# 1. Definir dónde se guardan los modelos (dentro de FINAL/models)
export OLLAMA_MODELS="$SCRIPT_DIR/models"

# 2. Definir host (localhost por defecto)
export OLLAMA_HOST="127.0.0.1:11434"

# 3. Asegurar que encuentre las librerías dinámicas locales si es necesario
export LD_LIBRARY_PATH="$SCRIPT_DIR/lib/ollama:$LD_LIBRARY_PATH"

# 4. Debug (opcional, descomentar si hay problemas)
# export OLLAMA_DEBUG=1

echo ">>> Iniciando Ollama Encapsulado..."
echo ">>> Modelos: $OLLAMA_MODELS"
echo ">>> Binario: $SCRIPT_DIR/bin/ollama"

# Ejecutar el servidor
exec "$SCRIPT_DIR/bin/ollama" serve
"""

    with open(launcher_path, "w") as f:
        f.write(script_content)
    
    launcher_path.chmod(0o755)
    print_status(f"Script de arranque creado: {launcher_path}")

def cleanup():
    """Limpia archivos temporales."""
    if TEMP_DIR.exists():
        shutil.rmtree(TEMP_DIR)
    print_status("Limpieza completada.")

def main():
    print("--- Instalador de Ollama Encapsulado (ProyectoPizza) ---")
    check_prerequisites()
    extract_archive()
    install_files()
    create_launcher()
    cleanup()
    
    print("\n" + "="*50)
    print("INSTALACIÓN COMPLETADA CON ÉXITO")
    print("="*50)
    print("Para iniciar el servidor Ollama, ejecuta:")
    print(f"  {BASE_DIR}/iniciar_ollama.sh")
    print("\nPara usarlo en otra terminal (cuando el servidor esté corriendo):")
    print(f"  {BASE_DIR}/bin/ollama list")
    print(f"  {BASE_DIR}/bin/ollama run llama3 (o el modelo que desees)")
    print("="*50)

if __name__ == "__main__":
    main()
