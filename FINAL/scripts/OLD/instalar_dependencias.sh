#!/bin/bash

# Script para configurar el entorno de Python encapsulado.
# Se debe ejecutar desde el directorio raíz `FINAL`.

echo "--- Creando Entorno Virtual en ./venv ---"
python3 -m venv venv

# Activar el entorno virtual
source venv/bin/activate

echo "--- Entorno Activado. Instalando dependencias Python... ---"

# Instalar las librerías necesarias desde pip
# Se usa --no-cache-dir para asegurar una instalación limpia si se re-ejecuta.
pip install --no-cache-dir -r requirements.txt

echo "--- Dependencias Python instaladas. ---"

echo "--- Ollama Binario ---"
echo "El binario de Ollama y sus librerías han sido instalados externamente (ej. mediante 'instalar-ollama.py')."
echo "Por favor, asegúrate de que Ollama esté instalado y el servidor iniciado antes de proceder con las pruebas."

echo "--- Instalación de dependencias completada. ---"
echo "Para activar el entorno manualmente, ejecuta: source venv/bin/activate"
