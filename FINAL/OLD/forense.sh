#!/bin/bash
# ------------------------------------------------------------------
# LANZADOR UNIVERSAL: Visor Forense de Datos
# ------------------------------------------------------------------

BASE_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
VENV_PYTHON="$BASE_DIR/venv/bin/python"
SCRIPT_TARGET="$BASE_DIR/scripts/visor_interno.py"

if [ ! -f "$VENV_PYTHON" ]; then
    echo "❌ ERROR: Entorno virtual no encontrado en $VENV_PYTHON"
    exit 1
fi

echo "microscopio Iniciando Visor Forense (LanceDB + Kuzu)..."
"$VENV_PYTHON" "$SCRIPT_TARGET" "$@"
