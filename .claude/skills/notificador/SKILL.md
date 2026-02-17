---
name: notificador
description: Envía notificaciones proactivas vía Telegram. Usa cuando necesites notificar eventos importantes, progreso de tareas, errores críticos, o confirmación de operaciones.
allowed-tools: Bash(python3 TRON/CORE/despachador.py notificar *)
---

# Notificador TRON

Sistema de alertas y notificaciones proactivas para mantener informado al operador.

## Comando principal

```
python3 TRON/CORE/despachador.py notificar "mensaje de notificación"
```

Envía mensajes a través de Telegram usando credenciales configuradas en variables de entorno.

## Tipos de notificaciones

### ✅ Notificaciones de éxito
- Operaciones completadas exitosamente
- Sincronizaciones Git exitosas
- Tareas programáticas finalizadas

### ⚠️ Notificaciones de advertencia
- Errores no críticos recuperables
- Límites cercanos a alcanzar
- Comportamientos inusuales

### 🚨 Notificaciones de error crítico
- Fallos en operaciones esenciales
- Errores de conexión irrecoverables
- Problemas de seguridad detectados

### 📊 Notificaciones de progreso
- Etapas completadas en procesos largos
- Métricas importantes alcanzadas
- Actualizaciones de estado

## Ejemplos prácticos

### Notificación de sincronización Git
```
python3 TRON/CORE/despachador.py notificar "✅ Sincronización Git completada exitosamente"
```

### Notificación de error
```
python3 TRON/CORE/despachador.py notificar "⚠️ Error en proceso de extracción: timeout de conexión"
```

### Notificación de progreso
```
python3 TRON/CORE/despachador.py notificar "📊 Progreso: 75% completado (15/20 tareas)"
```

## Integración automática

### Con gestor-git
La operación `nube` (sincronización Git) incluye notificación automática:
1. Ejecuta `python3 TRON/CORE/despachador.py nube`
2. Si es exitoso, envía: `"✅ Sincronización Git completada exitosamente"`
3. Si falla, envía: `"⚠️ Error en sincronización Git: [detalles]"`

### Con otras herramientas
Cualquier herramienta TRON puede incorporar notificaciones llamando al despachador.

## Configuración requerida

### Variables de entorno
```
export TELEGRAM_BOT_TOKEN="tu_bot_token"
export TELEGRAM_CHAT_ID="tu_chat_id"
```

### Verificación de configuración
```
python3 TRON/CORE/herramientas/mensajero_telegram.py --help
```

## Mejores prácticas

1. **Claridad**: Mensajes concisos pero informativos
2. **Emojis**: Usa emojis relevantes para categorización visual
3. **Contexto**: Incluye suficiente información para acción inmediata
4. **Frecuencia**: No satures con notificaciones triviales

## Notas de seguridad

- Las credenciales se almacenan en variables de entorno, no en código
- Los tokens de bot tienen permisos limitados
- Las notificaciones son unidireccionales (solo envío)
- No incluyas datos sensibles en mensajes