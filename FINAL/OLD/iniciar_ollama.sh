#!/bin/bash
# Script de arranque encapsulado para ProyectoPizza/FINAL

# Obtener la ruta absoluta donde reside este script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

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
