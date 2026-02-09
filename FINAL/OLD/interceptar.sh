#!/bin/bash
# ------------------------------------------------------------------
# LANZADOR UNIVERSAL: Interceptor Táctico
# ------------------------------------------------------------------

BASE_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
VENV_PYTHON="$BASE_DIR/venv/bin/python"
SCRIPT_TARGET="$BASE_DIR/scripts/interceptor_tactico.py"

if [ ! -f "$VENV_PYTHON" ]; then
    echo "❌ ERROR: Entorno virtual no encontrado en $VENV_PYTHON"
    exit 1
fi

echo "📡 Iniciando Interceptor Táctico..."
"$VENV_PYTHON" "$SCRIPT_TARGET" "$@"
