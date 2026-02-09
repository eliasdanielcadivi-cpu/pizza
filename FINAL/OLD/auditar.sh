#!/bin/bash
# ------------------------------------------------------------------
# LANZADOR UNIVERSAL: Auditoría de Ingesta Cognee
# Resuelve automáticamente el entorno virtual y las rutas.
# ------------------------------------------------------------------

# 1. Obtener la ruta absoluta donde reside este script (FINAL/)
BASE_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# 2. Definir rutas críticas
VENV_PYTHON="$BASE_DIR/venv/bin/python"
SCRIPT_TARGET="$BASE_DIR/scripts/auditoria_ingesta.py"

# 3. Validaciones de Seguridad
if [ ! -f "$VENV_PYTHON" ]; then
    echo "❌ ERROR CRÍTICO: No se encuentra el entorno virtual en:"
    echo "   $VENV_PYTHON"
    echo "   Por favor, ejecuta 'bash scripts/instalar_dependencias.sh' primero."
    exit 1
fi

if [ ! -f "$SCRIPT_TARGET" ]; then
    echo "❌ ERROR: No se encuentra el script Python objetivo en:"
    echo "   $SCRIPT_TARGET"
    exit 1
fi

# 4. Ejecución Encapsulada
echo "🛡️  Iniciando Auditoría de Ingesta (Entorno Aislado)..."
echo "📂 Directorio Base: $BASE_DIR"
echo "🐍 Intérprete: $VENV_PYTHON"
echo "--------------------------------------------------------"

# Ejecutar usando el Python del venv directamente
"$VENV_PYTHON" "$SCRIPT_TARGET" "$@"
