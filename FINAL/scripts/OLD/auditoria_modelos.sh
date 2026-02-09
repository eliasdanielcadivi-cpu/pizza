#!/bin/bash

# Configuración de la API de Ollama
OLLAMA_HOST="http://localhost:11434"

# Colores para la salida
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}=== INICIANDO AUDITORÍA DE MODELOS OLLAMA ===${NC}"

# 1. Obtener lista de modelos disponibles
echo "Consultando modelos instalados..."
MODELS_JSON=$(curl -s "${OLLAMA_HOST}/api/tags")

# Verificar si Ollama está corriendo
if [ -z "$MODELS_JSON" ]; then
    echo "❌ Error: No se pudo conectar con Ollama en $OLLAMA_HOST. ¿Está corriendo?"
    exit 1
fi

# Extraer nombres de los modelos
MODELS=$(echo "$MODELS_JSON" | jq -r '.models[].name')

echo -e "Modelos detectados: \n$MODELS"
echo "---------------------------------------------------"

# 2. Iterar sobre cada modelo y extraer detalles
for model in $MODELS; do
    echo -e "${GREEN}🔍 ANALIZANDO MODELO: $model ${NC}"
    
    # Llamada a la API /api/show para obtener detalles profundos
    DETAILS=$(curl -s -X POST "${OLLAMA_HOST}/api/show" -d "{\"name\": \"$model\"}")
    
    # Extraer datos clave usando jq
    # Modelfile: Contiene la definición base
    # Parameters: Los ajustes finos (temperatura, contexto, capas)
    # Template: La estructura del prompt
    
    echo -e "${YELLOW}--- PARÁMETROS CONFIGURADOS (Parameters) ---${NC}"
    echo "$DETAILS" | jq -r '.parameters // "No hay parámetros explícitos definidos."'
    
    echo -e "${YELLOW}--- INFORMACIÓN DEL MODELO (Details) ---${NC}"
    echo "$DETAILS" | jq -r '.details'
    
    echo -e "${YELLOW}--- PLANTILLA DE PROMPT (Template) ---${NC}"
    # Mostramos solo los primeros 200 caracteres para no saturar, o todo si prefieres
    echo "$DETAILS" | jq -r '.template' | head -n 10 
    echo "... (truncado)"

    echo -e "${YELLOW}--- SYSTEM PROMPT (Si existe) ---${NC}"
    echo "$DETAILS" | jq -r '.modelfile' | grep -i "SYSTEM" || echo "No System Prompt definido en el Modelfile."

    echo -e "${BLUE}---------------------------------------------------${NC}"
done

echo "✅ Auditoría finalizada."
