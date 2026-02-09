Puedes copiar y pegar el siguiente bloque en un archivo nuevo dentro de tu carpeta qdrant-docs:

Markdown

# Sincronización Local: Documentación de Qdrant

Este directorio contiene una copia local sincronizada únicamente de la carpeta `/content/documentation` del repositorio oficial de Qdrant.

**Repositorio Origen:** `https://github.com/qdrant/landing_page.git`
**Ruta Sincronizada:** `qdrant-landing/content/documentation`

---

## 1. Configuración Inicial (Historial)

Para referencia futura, este entorno se configuró utilizando **Git Sparse-Checkout** con los siguientes comandos:

```bash
# 1. Creación del directorio
mkdir qdrant-docs && cd qdrant-docs

# 2. Inicialización de Git y conexión con el remoto (sin descargar aún)
git init
git remote add -f origin [https://github.com/qdrant/landing_page.git](https://github.com/qdrant/landing_page.git)

# 3. Activación de Sparse-Checkout (descarga parcial)
git config core.sparseCheckout true

# 4. Definición de la carpeta específica a descargar
echo "qdrant-landing/content/documentation" >> .git/info/sparse-checkout

# 5. Descarga inicial
git pull origin master
2. Cómo Actualizar la Documentación
Dado que esto es un repositorio Git real, puedes actualizar el contenido cuando quieras para obtener los últimos cambios de la documentación oficial.

Opción A: Actualización Manual
Abre una terminal en esta carpeta y ejecuta:

Bash

git pull origin master
Opción B: Actualización Automática (Script)
Para actualizar sin tener que escribir comandos, puedes usar el script incluido actualizar_docs.sh.

Contenido del script recomendado (actualizar_docs.sh):

Bash

#!/bin/bash
echo "--- Iniciando actualización de documentación Qdrant ---"
cd "$(dirname "$0")"

# Descarga los cambios
git pull origin master

echo "--- Actualización completada ---"
Para ejecutarlo automáticamente (Cron / Tareas Programadas):
Si deseas que esto se ejecute solo cada día (por ejemplo, a las 9:00 AM), puedes añadirlo al crontab en Linux/Mac:

Ejecuta crontab -e

Añade la línea: 0 9 * * * /ruta/absoluta/a/tu/carpeta/qdrant-docs/actualizar_docs.sh >> /tmp/qdrant_update.log 2>&1

Solución de Problemas
Si alguna vez modificas archivos locales y git pull falla por conflictos, y no te importa perder tus cambios locales (solo quieres la versión oficial exacta), usa este comando para forzar la sincronización:

Bash

git fetch --all
git reset --hard origin/master

---

### Pasos extra para dejarlo listo:

1.  **Crea el script de automatización:**
    Crea un archivo llamado `actualizar_docs.sh` en la misma carpeta y pega el código que puse en la sección "Opción B" del LEEME.
2.  **Dale permisos de ejecución:**
    Ejecuta en la terminal:
    ```bash
    chmod +x actualizar_docs.sh
    ```

Ahora, cada vez que quieras actualizar, solo tienes que ejecutar `./actualizar_docs.sh` o configurar la tarea programada (cron) como se explica en el documento.

**¿Te gustaría que te explique cómo configurar el "cron" (automatización por reloj) paso a paso?**