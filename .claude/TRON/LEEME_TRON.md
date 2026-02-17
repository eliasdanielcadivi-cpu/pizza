--- START OF FILE LEEME_TRON.md ---

---
## 🌳 Árbol del Proyecto TRON: Una Estructura Orgánica y Racionalizada

Esta sección detalla la organización física del proyecto TRON, explicando la lógica detrás de la ubicación de cada archivo y directorio, en adherencia a los principios de "Nativo Primero", "Eficiencia Máxima", "Inteligencia Externalizada" y "Seguridad por Defecto".

```text
/home/daniel/tron/programas/ProyectoPizza/
├── .claude/                        # Configuración Nativa de la IA: Aquí reside la "mente" de Claude.
│   ├── CLAUDE.md                   # Puntero Ligero de la IA.
│   ├── settings.json               # Firewall y Hooks de la IA.
│   ├── rules/                      # Reglas Operativas de la IA.
│   │   └── protocolos_tron.md      # Biblia Operacional de la IA.
│   └── skills/                     # Skills de Claude Code.
├── TRON/                           # Módulo Central TRON: Sistema operativo de proyectos.
│   ├── bin/                        # [NUEVO] Binarios y Bootstrap del Sistema.
│   │   ├── tron_boot.py            # EL INYECTOR (Bootstrap): Script de inicio y gestión de entorno.
│   │   ├── tron_config.yaml        # Configuración Maestra: Credenciales y perfiles (YAML).
│   │   └── verificador.py          # Script de diagnóstico para validar inyección de variables.
│   ├── CORE/                       # Corazón del Sistema: Ejecutables y herramientas.
│   │   ├── comandos/               # Ejemplos de Comandos.
│   │   ├── despachador.py          # El Orquestador Central (Herramientas internas).
│   │   ├── herramientas/           # Arsenal de Herramientas (Vigía, Escriba, Laboratorio, Mensajero).
│   │   ├── __pycache__/            # Caché de Python.
│   │   ├── requirements.txt        # Dependencias de Python CORE.
│   │   └── utilidades/             # Utilidades de Soporte (Verificador de peso).
│   ├── docs/                       # Conocimiento del Sistema (Identidad).
│   ├── gestion/                    # Gestión del Proyecto (Tareas, Planes).
│   ├── LEEME_TRON.md               # Manual Operativo de TRON (Este documento).
│   └── resultados/                 # Salidas del Sistema.
```

---

# 🍕 TRON CORE: Sistema Operativo para Proyectos (Plantilla Maestra)

---
## ÚLTIMAS ACTUALIZACIONES (2026-01-05)
**Nota:** Todas las actualizaciones y mejoras se registran en la parte superior de este documento.

### Implementación del Bootstrap de Entorno (`iaRouter`)
Se ha introducido una capa de abstracción superior para gestionar la inyección de credenciales y variables de entorno de forma segura y transparente.
*   **El Inyector (`TRON/bin/tron_boot.py`):** Un programa de "Reemplazo de Proceso" que carga configuraciones desde un YAML centralizado y lanza subprocesos (como `claude` o `python`) con el entorno inyectado, sin ensuciar la terminal del usuario.
*   **Configuración Centralizada (`TRON/bin/tron_config.yaml`):** Reemplaza los antiguos scripts de shell y JSONs dispersos. Permite definir perfiles de ejecución (ej. `deepseek`, `openrouter`) y estrategias de autenticación complejas (como anular claves API específicas para evitar conflictos).
*   **Comando Global `iaRouter`:** Enlace simbólico en `/usr/bin/iaRouter` que permite invocar el entorno TRON desde cualquier ubicación del sistema ("desde el espacio").
*   **Soporte Multi-Proveedor para Claude Code:**
    *   **Modo DeepSeek:** Configura `claude` para usar la API de DeepSeek con compatibilidad Anthropic y timeouts extendidos.
    *   **Modo OpenRouter:** Configura `claude` para usar OpenRouter, permitiendo la inyección dinámica de modelos (ej. `google/gemini-2.0-flash-001`) directamente desde la línea de comandos.

### Arquitectura Refactorizada: TRON V2 "Bare Metal"
El sistema TRON ha sido refactorizado para adherirse estrictamente a los principios de "Nativo Primero, Eficiencia Máxima", "Inteligencia Externalizada" y "Seguridad por Defecto". Esto implica:
*   **Gestión Centralizada de la IA:** Se ha implementado un nuevo directorio `.claude/` en la raíz del proyecto para la configuración de la IA.
*   **Nueva Herramienta: EL_LABORATORIO (`herramientas/buscador_google_labs.py`):** Búsqueda web avanzada eficiente en tokens.
*   **Nueva Utilidad: EL_VERIFICADOR (`utilidades/verificador_peso.py`):** Hook de seguridad para tamaño de archivos.
*   **Escriba Mejorado (`herramientas/gestion_git.py`):** Uso de `git revert` por defecto.

---

Este directorio es el **Córtex** de la inteligencia local para cualquier proyecto. Está diseñado como una plantilla ligera, eficaz y económicamente inteligente, adaptable a diversos contextos.

## Arquitectura del Arsenal

El CORE de TRON consta de los siguientes módulos:

### Capa de Bootstrap (Nivel Sistema)
*   **EL INYECTOR (`bin/tron_boot.py`):** Es la puerta de entrada al ecosistema. Su función es preparar el "terreno" (variables de entorno, claves API, rutas) y luego desaparecer, cediendo el control al programa que el usuario desea ejecutar (`claude`, `python`, etc.). Utiliza `os.execvpe` para un reemplazo de proceso limpio.

### Capa de Herramientas (Nivel Proyecto)
Orquestados por un "Despachador" central:
*   **EL_DESPACHADOR (`CORE/despachador.py`):** El orquestador central para herramientas internas.
*   **EL_VIGÍA (`CORE/herramientas/explorador_web.py`):** Destilación de contenido web.
*   **EL_LABORATORIO (`CORE/herramientas/buscador_google_labs.py`):** Búsqueda web avanzada.
*   **EL_ESCRIBA (`CORE/herramientas/gestion_git.py`):** Gestión avanzada de Git.
*   **EL_MENSAJERO (`CORE/herramientas/mensajero_telegram.py`):** Sistema de notificación.
*   **EL_VERIFICADOR (`CORE/utilidades/verificador_peso.py`):** Hook de seguridad.

---

## Instalación y Adaptación de la Plantilla a un Nuevo Proyecto

Para usar TRON CORE en un nuevo proyecto:

1.  **Copia la Estructura:**
    Copia el directorio `TRON` completo a la raíz de tu nuevo proyecto.

    ```bash
    cp -r /origen/TRON /destino/mi_nuevo_proyecto/TRON/
    ```

2.  **Inicializa Git y Configura Remoto:**
    ```bash
    cd /destino/mi_nuevo_proyecto/
    git init
    git remote add origin <URL_REMOTO>
    ```

3.  **Instala Dependencias (Python):**
    ```bash
    cd TRON/CORE/
    pip install -r requirements.txt
    pip install pyyaml  # Necesario para el Bootstrap
    ```

4.  **Configura el Bootstrap (iaRouter):**
    *   Edita `TRON/bin/tron_config.yaml` con tus credenciales reales.
    *   Dale permisos de ejecución al inyector:
        ```bash
        chmod +x /destino/mi_nuevo_proyecto/TRON/bin/tron_boot.py
        ```
    *   **Crea el Enlace Simbólico Global:** Esto permite ejecutar TRON desde cualquier lugar.
        ```bash
        sudo ln -vf -s /destino/mi_nuevo_proyecto/TRON/bin/tron_boot.py /usr/bin/iaRouter
        ```

5.  **Configura Herramientas Internas:**
    *   Edita `TRON/CORE/herramientas/mensajero_telegram.py` (Tokens).
    *   Otorga permisos a los scripts del CORE.

6.  **Primer Commit:**
    ```bash
    git add TRON/
    git commit -m "TRON: Sistema inicializado."
    ```

---

## 🚀 Guía de Uso del Bootstrap (`iaRouter`)

El comando `iaRouter` (o `tron` si decidiste llamarlo así) es tu navaja suiza. Carga el entorno necesario y lanza el programa que le pidas.

### Configuración (`tron_config.yaml`)
El archivo YAML en `TRON/bin/` define los perfiles. Un ejemplo de estructura:

```yaml
keys:
  deepseek_live: "sk-..."
  openrouter_live: "sk-or-..."

profiles:
  deepseek:
    base_url: "https://api.deepseek.com/anthropic"
    env_vars:
      API_TIMEOUT_MS: "600000"
    auth_strategy: "deepseek_mode" # Usa Key como Token y API Key

  openrouter:
    base_url: "https://openrouter.ai/api"
    env_vars:
      ANTHROPIC_API_KEY: "" # Fuerza vacío para evitar conflictos
    auth_strategy: "openrouter_mode"
```

### Comandos de Ejecución

**1. Modo DeepSeek (Estándar):**
Ejecuta `claude` (Claude Code) usando la API de DeepSeek.
```bash
iaRouter deepseek claude
```

**2. Modo OpenRouter (Modelo por Defecto):**
Ejecuta `claude` usando el modelo definido en el YAML (`claude-3.5-sonnet`).
```bash
iaRouter openrouter claude
```

**3. Modo OpenRouter (Inyección de Modelo Dinámico):**
Ejecuta `claude` forzando un modelo específico de OpenRouter. El inyector detecta el formato `proveedor/modelo` y ajusta las variables automáticamente.
```bash
iaRouter openrouter google/gemini-2.0-flash-001 claude
```
*(Esto permite usar modelos de Google, Meta, etc., dentro de la interfaz de Claude Code).*

**4. Ejecución de Scripts Python:**
Puedes lanzar cualquier script que necesite las credenciales inyectadas.
```bash
iaRouter deepseek python3 mi_script_loco.py
```

**5. Diagnóstico:**
Para verificar qué variables se están inyectando realmente:
```bash
iaRouter deepseek python3 TRON/bin/verificador.py
```

---

## Paradigma de Interacción: Inteligencia Externalizada

Debido a que el entorno tiene limitaciones específicas, la "inteligencia" del agente se externaliza en archivos de protocolos y una identidad definida.

*   **Reglas Operativas (`.claude/rules/protocolos_tron.md`):** Manual de operaciones de la IA. Mapea comandos naturales a comandos de terminal.
*   **Identidad (`TRON/CORE/docs/IDENTIDAD_SISTEMA.md`):** Define la personalidad y filosofía.

### Comandos Rápidos (Herramientas Internas):

Estos comandos se ejecutan típicamente a través del `despachador.py`, el cual puede ser invocado directamente o mediante el entorno inyectado si se requiere acceso a APIs externas.

*   **Explorar la Web:** `python3 TRON/CORE/despachador.py explorar_avanzado "query"`
*   **Guardar (Checkpoint):** `python3 TRON/CORE/despachador.py guardar "mensaje"`
*   **Volver (Revertir):** `python3 TRON/CORE/despachador.py volver 1`
*   **Sincronizar Nube:** `python3 TRON/CORE/despachador.py nube`

<h2>Hooks y Automatización (Emulado)</h2>

El agente (yo) emulará la funcionalidad de los hooks automáticos. Por ejemplo:
*   **Auto-Memoria:** Tras cada edición (`Write/Edit`), ejecutaré `guardar`.
*   **Notificaciones:** Al completar tareas críticas.
*   **Verificación de Archivos Grandes:** `EL_VERIFICADOR` se ejecutará antes de operaciones críticas para prevenir subidas accidentales de archivos pesados.

---

<h2>Configuración para Repositorios Privados (Recomendado: SSH)</h2>

Para que TRON CORE pueda interactuar de forma automática y segura con repositorios privados (ej. `git push`), es fundamental configurar la autenticación mediante claves SSH.

### Pasos para Configurar una Clave SSH Dedicada

1.  **Generar una nueva clave SSH:**
    ```bash
    ssh-keygen -t rsa -b 4096 -C "tu_email@example.com" -f ~/.ssh/id_rsa_pizza
    ```

2.  **Añadir la clave pública a GitHub:**
    Copia el contenido de `~/.ssh/id_rsa_pizza.pub` y agrégalo como "Deploy Key" en tu repositorio.

3.  **Configurar alias SSH en `~/.ssh/config`:**
    ```
    Host github-pizza
      HostName github.com
      User git
      IdentityFile ~/.ssh/id_rsa_pizza
      IdentitiesOnly yes
    ```

---

## 🎯 Funcionamiento de Skills Claude Code

Las Skills en `.claude/skills/` son archivos `.md` con metadatos YAML que enseñan a Claude a usar herramientas TRON. **Se activan automáticamente** cuando tu solicitud coincide semánticamente con su descripción.

**Puntos clave:**
- **Activación semántica**: Claude decide cuándo usar una Skill.
- **Eficiencia de tokens**: Externalizan conocimiento complejo.
- **Permisos específicos**: Definen `allowed-tools`.

---

<h2>Interacción con Agentes Externos (Ej. `iaRouter ... claude`)</h2>

Para interactuar con agentes externos como `claude` (Claude Code) en modo no interactivo (sin cabeza) y sin que requiera confirmación manual, se recomienda usar el Bootstrap configurado:

```bash
iaRouter deepseek claude -p --dangerously-skip-permissions "Tu prompt aquí"
```

**Puntos Clave:**
*   **`iaRouter deepseek`**: Carga el entorno necesario (API Keys, URLs) antes de llamar a Claude.
*   **`-p` (print mode):** Imprime la respuesta a stdout.
*   **`--dangerously-skip-permissions`:** Evita confirmaciones manuales. **Precaución:** Otorga permiso total sobre el sistema de archivos.
*   **Autogestión de Salida:** Indica en el prompt que guarde resultados en archivos (ej. JSON) para que TRON CORE pueda procesarlos posteriormente.




--- START OF FILE LEEME_TRON.md (Actualización del Anexo) ---

## ⚡ Anexo: TRON Master Bootstrap (v3.1 - Soporte Headless & Scripting)

Esta sección documenta la versión final del ejecutable **`tron`**. El sistema ha evolucionado para detectar inteligentemente si el usuario desea interactuar con el chat, ejecutar comandos de automatización ("headless") o inyectar credenciales a programas externos.

### Filosofía de Diseño: "Context Aware"
El script `tron` analiza los argumentos de entrada para decidir su comportamiento:
1.  **Si ve flags (ej. `-p`)**: Asume que quieres automatizar `claude` y pasa los argumentos directamente.
2.  **Si ve `--router`**: Activa el menú interactivo de selección de modelos.
3.  **Si ve un comando externo (ej. `python3`)**: Actúa como un *wrapper* silencioso, inyectando variables y ejecutando tu programa.
4.  **Si no ve nada**: Lanza la sesión de chat interactiva por defecto (DeepSeek).

### Guía de Referencia de Comandos

#### 1. Modo Interactivo (Chat)
Para el trabajo diario de codificación.

*   **Velocidad Máxima (DeepSeek):**
    ```bash
    tron
    ```
*   **Exploración (Menú OpenRouter):**
    ```bash
    tron --router
    ```

#### 2. Modo Scripting con Claude (Headless)
Ideal para tuberías (pipes) de Linux, logs y tareas rápidas sin entrar al chat. `tron` detecta automáticamente los argumentos que empiezan por `-`.

*   **Consulta Rápida (One-Liner):**
    ```bash
    tron -p "Explícame brevemente qué hace este directorio"
    ```
    *(Usa DeepSeek por defecto para máxima economía).*

*   **Tuberías (Pipes):**
    ```bash
    cat error.log | tron -p "Analiza este error y propón una solución"
    ```

*   **Automatización Peligrosa (CI/CD):**
    Ejecuta cambios sin solicitar confirmación manual.
    ```bash
    tron -p --dangerously-skip-permissions "Refactoriza main.py aplicando PEP8"
    ```

*   **Scripting con Modelo Específico:**
    ```bash
    tron openrouter google/gemini-2.0-flash-001 -p "Responde en JSON"
    ```

#### 3. Modo Wrapper Universal (Entorno)
Permite que **otros lenguajes** (Python, Node, Bash) utilicen las credenciales gestionadas por TRON sin tener que configurar `.env` o exportar variables manualmente.

*   **Ejecutar script Python con credenciales:**
    ```bash
    tron deepseek python3 mi_bot_ventas.py
    ```
    *(El script `mi_bot_ventas.py` tendrá acceso a `ANTHROPIC_API_KEY` automáticamente).*

*   **Ejecutar herramientas del sistema:**
    ```bash
    tron openrouter env | grep ANTHROPIC
    ```

### Configuración Maestra (`tron_config.yaml`)

Ubicación: `TRON/bin/tron_config.yaml`

```yaml
keys:
  deepseek_live: "sk-..."
  openrouter_live: "sk-or-..."

global_env:
  CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC: "1"

profiles:
  deepseek:
    base_url: "https://api.deepseek.com/anthropic"
    env_vars:
      ANTHROPIC_MODEL: "deepseek-chat"
      API_TIMEOUT_MS: "600000"
    auth_strategy: "deepseek_mode"
    provider_key_ref: "deepseek_live"

  openrouter:
    base_url: "https://openrouter.ai/api"
    env_vars:
      ANTHROPIC_API_KEY: "" # Requerido vacío para OpenRouter
    auth_strategy: "openrouter_mode"
    provider_key_ref: "openrouter_live"
```

### Instalación

```bash
chmod +x /ruta/al/proyecto/TRON/bin/tron
sudo ln -vf -s /ruta/al/proyecto/TRON/bin/tron /usr/bin/tron
```

---
**Fin del Anexo**

## 🔄 Actualización: TRON v4.0 - "El Orquestador Inteligente"

La versión 4.0 de TRON introduce una arquitectura completamente reescrita con un enfoque orientado a objetos, gestión inteligente de modelos, contabilidad de tokens y costos, y soporte para ejecución en modo batch.

### Características Principales

1. **Arquitectura Orientada a Objetos:**
   - `TronCLI`: Clase principal que orquesta la ejecución
   - `TronDBManager`: Clase que gestiona toda la interacción con la base de datos

2. **Gestión Inteligente de Modelos:**
   - Selección inteligente de modelos gratuitos de OpenRouter
   - Sistema de salud de modelos con penalización por fallos
   - Alternancia automática a modelos gratuitos saludables cuando el solicitado está en cooldown

3. **Contabilidad de Tokens y Costos:**
   - Registro detallado de tokens de entrada y salida
   - Cálculo automático de costos por ejecución
   - Visualización del balance de OpenRouter antes de la ejecución

4. **Modo Batch:**
   - Nuevo argumento `--batch` para ejecución persistente
   - Reintentos automáticos con espera exponencial
   - Manejo inteligente de fallos y selección de modelos alternativos

5. **Menú Interactivo de Modelos:**
   - Visualización de modelos gratuitos y de bajo costo
   - Indicadores de salud de los modelos
   - Selección interactiva de modelos con `--router`

### Comandos Actualizados

#### Modo Batch
Ejecuta comandos en modo persistente con reintentos automáticos:
```bash
tron --batch openrouter claude -p "prompt persistente"
```

#### Visualización de Balance
El sistema muestra automáticamente el balance de OpenRouter y el costo estimado antes de ejecutar comandos:
```bash
tron openrouter claude -p "prompt"
```

#### Selección Inteligente
La selección inteligente se aplica automáticamente cuando se usan modelos de OpenRouter:
```bash
tron openrouter google/gemini-flash-1.5 claude -p "prompt"
```

### Herramientas de Monitorización

TRON v4.0 incluye herramientas para monitorear el uso y el saldo:

#### Resumen Rápido
Obtén un resumen conciso de uso y saldo para monitoreo diario:
```bash
python3 TRON/bin/resumen.py
```

#### Estadísticas Detalladas
Visualiza estadísticas completas de uso, saldo y consumo de tokens:
```bash
python3 TRON/bin/monitorizacion.py
```

#### Reportes Periódicos
Genera reportes detallados por período:
```bash
python3 TRON/bin/reportes.py daily     # Reporte diario
python3 TRON/bin/reportes.py weekly    # Reporte semanal
python3 TRON/bin/reportes.py monthly   # Reporte mensual
```

Estos reportes incluyen información sobre:
- Ejecuciones totales y por tipo (gratuitas vs de pago)
- Consumo de tokens (entrada y salida)
- Costos acumulados
- Modelos más utilizados
- Datos exportados en formato CSV para análisis adicional

### Configuración Actualizada

La configuración ahora incluye credenciales para PocketBase:

```yaml
keys:
  deepseek_live: "sk-..."
  openrouter_live: "sk-or-..."
  pocketbase_user: "email@usuario.com"
  pocketbase_pass: "contraseña"

global_env:
  CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC: "1"

profiles:
  deepseek:
    base_url: "https://api.deepseek.com/anthropic"
    env_vars:
      ANTHROPIC_MODEL: "deepseek-chat"
      API_TIMEOUT_MS: "600000"
    auth_strategy: "deepseek_mode"
    provider_key_ref: "deepseek_live"

  openrouter:
    base_url: "https://openrouter.ai/api"
    env_vars:
      ANTHROPIC_API_KEY: "" # Requerido vacío para OpenRouter
    auth_strategy: "openrouter_mode"
    provider_key_ref: "openrouter_live"
```

---
**Fin del Anexo**

## 🛠️ Solución de Problemas y Diagnóstico

Esta sección aborda los errores más comunes relacionados con la nueva arquitectura Bootstrap (`iaRouter`) y la integración con Claude Code.

### 1. Error: `iaRouter: command not found`
**Causa:** El enlace simbólico no se creó correctamente o `/usr/bin` no está en tu `$PATH` (raro).
**Solución:**
Vuelve a crear el enlace simbólico con permisos de superusuario:
```bash
sudo ln -vf -s /ruta/a/tu/proyecto/TRON/bin/tron_boot.py /usr/bin/iaRouter
```

### 2. Error: `Permission denied` al ejecutar `iaRouter`
**Causa:** El script `tron_boot.py` no tiene permisos de ejecución.
**Solución:**
```bash
chmod +x /ruta/a/tu/proyecto/TRON/bin/tron_boot.py
```

### 3. Las variables aparecen como `[VACÍO/NULL]`
**Diagnóstico:** Ejecuta el verificador: `iaRouter deepseek python3 TRON/bin/verificador.py`
**Causas Posibles:**
*   **Perfil Incorrecto:** Estás usando un perfil en el YAML que no tiene esas variables definidas.
*   **YAML Mal Formado:** Revisa la indentación de `tron_config.yaml`.
*   **Ruta Incorrecta:** El `tron_boot.py` no encuentra el `tron_config.yaml`. Asegúrate de que ambos archivos estén en la misma carpeta `TRON/bin/`.

### 4. Claude Code se desconecta o da timeout
**Causa:** Modelos como DeepSeek pueden tardar más en responder que el timeout por defecto de Claude.
**Solución:**
Verifica que tu perfil en `tron_config.yaml` tenga la variable `API_TIMEOUT_MS` configurada a un valor alto (ej. `600000` para 10 minutos).

### 5. Error de Autenticación en OpenRouter
**Causa:** Conflicto de claves. OpenRouter requiere que `ANTHROPIC_API_KEY` esté vacía, pero a veces configuraciones globales del sistema (en `.bashrc`) interfieren.
**Solución:**
El sistema `iaRouter` fuerza `ANTHROPIC_API_KEY=""` en el perfil `openrouter`. Confía en el Bootstrap y no configures estas variables manualmente en tu terminal antes de ejecutar el comando.

---

## 🧠 Glosario Técnico del Sistema

*   **Bootstrap / Inyector (`tron_boot.py`):**
    Programa inicial que configura el entorno necesario (variables, rutas) y luego se *reemplaza a sí mismo* en memoria por el programa objetivo. A diferencia de un script de shell normal, no deja procesos "padre" innecesarios.

*   **Reemplazo de Proceso (`os.execvpe`):**
    Técnica utilizada por el Inyector. En lugar de crear un subproceso (lo que mantendría a Python ocupando memoria), el sistema operativo destruye el proceso de Python y pone al nuevo comando (ej. `claude`) en su lugar, heredando el entorno modificado.

*   **Perfil de Ejecución:**
    Conjunto de configuraciones (URL base, claves, modelo por defecto) definido en el YAML. Permite cambiar el comportamiento completo del sistema (de DeepSeek a OpenRouter) cambiando solo una palabra en el comando.

*   **Hook de Seguridad:**
    Script (como `verificador_peso.py`) que se ejecuta automáticamente *antes* de una acción crítica (como un commit) para validar que se cumplan ciertas condiciones (ej. no subir archivos de 100MB).

---

## 📝 Mantenimiento y Extensión

### Agregar Nuevos Proveedores
Para añadir un nuevo proveedor de IA (ej. una API local con LM Studio):

1.  Abre `TRON/bin/tron_config.yaml`.
2.  Añade la clave (si es necesaria) en la sección `keys`.
3.  Crea un nuevo bloque bajo `profiles`:

```yaml
  local_lmstudio:
    base_url: "http://localhost:1234/v1"
    env_vars:
      ANTHROPIC_MODEL: "local-model"
    auth_strategy: "direct_token" # O crea una nueva estrategia en tron_boot.py si es compleja
    provider_key_ref: "deepseek_live" # O una clave dummy si no se requiere
```

4.  Ejecuta: `iaRouter local_lmstudio claude`

### Actualización del Sistema
Si actualizas el código de `tron_boot.py`, no necesitas reinstalar el enlace simbólico en `/usr/bin/iaRouter`, ya que este apunta al archivo físico. Los cambios son inmediatos.

---
**Fin del Documento LEEME_TRON.md**