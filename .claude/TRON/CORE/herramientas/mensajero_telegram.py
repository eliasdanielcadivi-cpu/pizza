#!/usr/bin/env python3
import requests
import os
import sys

# Configuración: DEBES REEMPLAZAR ESTOS VALORES
# Puedes usar variables de entorno o colocarlos directamente aquí (menos seguro para el token)
TOKEN = "8097911073:AAEO3jMOjbLn29N2dKKg-9gC1-ecc45v3_E" # Reemplaza con tu token de BotFather
CHAT_ID = "6907170130" # Este es el Chat ID que me proporcionaste

def enviar_notificacion(mensaje):
    """Envía un mensaje de texto al canal de TRON."""
    # Intentar obtener el token de una variable de entorno si no está seteado directamente
    actual_token = os.getenv("TRON_TELEGRAM_TOKEN", TOKEN)

    if actual_token == "TU_BOT_TOKEN_AQUI":
        return "❌ Error: El token de Telegram no ha sido configurado. Por favor, edita 'herramientas/mensajero_telegram.py' o configura la variable de entorno TRON_TELEGRAM_TOKEN."

    url = f"https://api.telegram.org/bot{actual_token}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": f"🍕 TRON INFORMA:\n{mensaje}",
        "parse_mode": "Markdown"
    }
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status() # Lanza una excepción para códigos de estado de error HTTP
        return f"✅ Notificación enviada (código: {response.status_code})"
    except requests.exceptions.RequestException as e:
        return f"❌ Error de comunicación con Telegram: {str(e)}"
    except Exception as e:
        return f"❌ Error inesperado al enviar notificación: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 mensajero_telegram.py <mensaje>")
        sys.exit(1)
    
    mensaje_a_enviar = sys.argv[1]
    print(enviar_notificacion(mensaje_a_enviar))
