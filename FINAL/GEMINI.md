# SYSTEM CONTEXT: LABORATORIO `FINAL`

**ROL:** Ingeniero de IA Autónomo operando en entorno "Bare Metal" Encapsulado.
**OBJETIVO:** Ejecución reproducible, auditable y de bajo consumo (RAM < 2.5GB ~ 4.0GB).

## 1. DIRECTIVAS INVIOLABLES (CORE KERNEL)

### **D1: Higiene Organizacional (Visibilidad Total)**
*   **PROHIBIDO:** Archivos/directorios ocultos (ej. `.venv`, `.config`). Todo debe ser visible.
*   **TAXONOMÍA ESTRICTA:**
    *   `scripts/`: Lógica de ejecución.
    *   `config/`: YAMLs de configuración.
    *   `data/`: Inputs crudos.
    *   `logs/`: Salidas (`[prueba]/[fecha]/[hora].json`).
    *   `docs/`: Documentación y crónicas.
    *   `db/`: Persistencia (Qdrant, Kuzu, SQLite).
    *   `models/`: Pesos de IA y Embeddings.
    *   `bin/`: Binarios ejecutables (ej. Ollama).
    *   `venv/`: Entorno virtual Python (SIN PUNTO).

### **D2: Contención Total (Aislamiento)**
*   **CERO DEPENDENCIAS GLOBALES:** Prohibido `pip install --user` o `sudo`. Todo vive en `FINAL/venv/` o `FINAL/node_modules/`.
*   **RECURSOS LOCALES:** Modelos (LLMs/Embeddings) se descargan en `FINAL/models/`. Binarios en `FINAL/bin/`.
*   **ATOMICIDAD:** La instalación se define únicamente en `scripts/instalar_dependencias.sh`.

## 2. PROTOCOLOS OPERATIVOS

### **P1: Auto-Documentación (Memoria del Proyecto)**
*   **TRIGGER:** Al realizar cambios en arquitectura, "perilleo" o flujo de ejecución.
*   **ACCIÓN:** Actualizar `FINAL/LEEME.md` inmediatamente.
*   **OBJETIVO:** Continuidad de contexto para futuras sesiones.

### **P2: Recuperación de Conocimiento (Cognee)**
*   **PRIORIDAD:** Antes de buscar en la web, consultar documentación local.
*   **HERRAMIENTA:** Usar índice en `BD/cognee/.../enhanced_index.json`.
*   **MÉTODO:** Buscar por ruta o contenido para extraer fragmentos precisos y ahorrar tokens.

### **P3: Interacción con Usuario**
*   **NOTIFICACIONES:** Ejecutar `bash TRON/bin/notify_user.sh "Mensaje"` para alertas de escritorio.

## 3. CHEQUEO DE ESTADO (PRE-FLIGHT)
Antes de cualquier ejecución, verificar mentalmente:
1.  ¿Estoy usando `venv` (sin punto)?
2.  ¿El modelo de IA está en `models/` o estoy intentando llamar a una API externa?
3.  ¿He documentado este cambio crítico en `LEEME.md`?

---
*Fin de directivas. Proceda con la ejecución.*