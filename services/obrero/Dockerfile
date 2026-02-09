# Usar una imagen base de Node.js delgada
FROM node:20-slim

# Establecer el directorio de trabajo
WORKDIR /app

# Copiar el package.json y package-lock.json (si existe)
COPY package*.json ./

# Instalar las dependencias
RUN npm install

# Copiar el script del obrero
COPY obrero.js .

# El comando por defecto para ejecutar cuando el contenedor inicie
# Espera que el JSON sea enviado a través de stdin
CMD ["node", "obrero.js"]
