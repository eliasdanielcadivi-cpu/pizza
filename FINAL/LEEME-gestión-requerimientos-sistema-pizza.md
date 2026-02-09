¡Entendido! Vamos a limpiar ese "arroz con mango" mnemotécnico.

Aquí tienes tu script **`pizza`** refinado. Ahora los comandos `actz` indican claramente la dirección del flujo de datos (del archivo al entorno, del entorno al archivo, o de internet al entorno).

### 📜 El Script Maestro (`./pizza`)

Copia esto en tu archivo. Incluye ayuda interna y comentarios explicativos para que tú (o cualquiera) entienda qué pasa "bajo el capó".

```bash
#!/bin/bash

# =============================================================================
# SCRIPT ENCAPSULADOR DE PROYECTO (WRAPPER)
# =============================================================================
# Este script actúa como un "semáforo":
# 1. Si es un comando de gestión (install, actz...), llama a uv.
# 2. Si es cualquier otra cosa, asume que es tu código y llama a Python.
# =============================================================================

# --- 1. CONFIGURACIÓN DEL ENTORNO ---
# Detectamos dónde está este script para que funcione desde cualquier carpeta
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV="$DIR/.venv"
REQ="$DIR/requirements.txt"

# Exportamos la variable para que 'uv' sepa dónde trabajar sin preguntarle
export VIRTUAL_ENV="$VENV"

# --- 2. CONTROL DE FLUJO (DISPATCHER) ---

case "$1" in

    # --- AYUDA ---
    help|ayuda|-h|--help)
        echo "🍕 MENU DE COMANDOS PIZZA 🍕"
        echo "--------------------------------------------------------"
        echo " install [paq] : Instala un paquete (Ej: ./pizza install pandas)"
        echo " remove [paq]  : Desinstala un paquete"
        echo " actzVenv      : (TXT -> VENV) Iguala el entorno al archivo txt (Sincronizar)"
        echo " actzReq       : (VENV -> TXT) Guarda lo instalado en el archivo txt (Congelar)"
        echo " actzDep       : (WEB -> VENV) Busca y descarga versiones nuevas de todo"
        echo " [archivo.py]  : Ejecuta cualquier script python"
        echo "--------------------------------------------------------"
        ;;

    # --- GESTIÓN DE PAQUETES (CRUD) ---
    install)
        # Pasa todos los argumentos extra ($@) a uv
        echo "📦 Instalando..."
        uv pip install "${@:2}"
        ;;
        
    remove|uninstall)
        echo "🗑️  Eliminando..."
        uv pip uninstall "${@:2}"
        ;;

    # --- FLUJO DE ACTUALIZACIÓN (MNEMOTÉCNICOS) ---
    
    actzVenv)
        # Sincronización estricta: El archivo .txt manda.
        # Si instalaste algo manual y no lo guardaste, esto lo borra.
        echo "🔄 Sincronizando: TXT ➔ ENTORNO VIRTUAL..."
        uv pip sync "$REQ"
        ;;

    actzReq)
        # Congelado: Lo que hay en el entorno se escribe en el txt.
        echo "💾 Guardando: ENTORNO VIRTUAL ➔ TXT..."
        uv pip freeze > "$REQ"
        ;;

    actzDep)
        # Upgrade: Busca versiones más nuevas en internet.
        echo "🚀 Actualizando: INTERNET ➔ ENTORNO VIRTUAL..."
        # Actualiza basándose en lo que ya tienes listado
        uv pip install --upgrade -r "$REQ"
        ;;

    # --- EJECUCIÓN DE CÓDIGO (DEFAULT) ---
    *)
        # Si no es ningún comando anterior, ejecutamos Python.
        # "$@" pasa todos los argumentos tal cual (ej: main.py --verbose)
        exec "$VENV/bin/python" "$@"
        ;;
esac

```

---

### ⚡ Tu Nueva Chuleta (Tabla Periódica)

> **Recuerda:** Dale permisos de ejecución una sola vez: `chmod +x pizza`

| Comando (Alias) | Mnemotecnia (Flujo) | Acción Real |
| --- | --- | --- |
| `./pizza ayuda` | ❓ | Muestra el menú de opciones. |
| `./pizza script.py` | 🐍 **Run** | Ejecuta tu código Python dentro del entorno. |
| `./pizza install x` | ➕ **Add** | Instala el paquete `x` rápidamente. |
| `./pizza remove x` | ➖ **Del** | Elimina el paquete `x`. |
| `./pizza actzVenv` | 📄 **➔** 💻 | **Sync**: Obliga al entorno a ser idéntico al txt. |
| `./pizza actzReq` | 💻 **➔** 📄 | **Save**: Guarda lo que tienes instalado en el txt. |
| `./pizza actzDep` | 🌐 **➔** 💻 | **Upgrade**: Descarga las versiones más nuevas de internet. |

### 🧠 Diagrama Mental del "Arroz con Mango" resuelto

* **`actzReq` (Requerimientos):** "¡Escribe el recibo!" (Guarda en papel lo que compraste).
* **`actzVenv` (VirtualEnv):** "¡Lee la receta!" (Si dice 3 huevos y tienes 4, tira uno. Haz que coincida).
* **`actzDep` (Dependencias):** "¡Trae mercancía fresca!" (Ve al mercado y busca si hay versiones mejores).
