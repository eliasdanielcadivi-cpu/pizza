#!/usr/bin/env python3
import sys
import os
import subprocess
import json

# Añadir el directorio de herramientas al path para que encuentre los módulos
script_dir = os.path.dirname(os.path.abspath(__file__))
herramientas_dir = os.path.join(script_dir, "herramientas")
sys.path.append(herramientas_dir)

from gestion_git import crear_punto_restauracion, viajar_al_pasado, respaldo_nube
from mensajero_telegram import enviar_notificacion
from buscador_google_labs import busqueda_avanzada_google
from consultor_documentacion import consultar_documentacion

# No importamos otear_horizonte porque lo llamaremos como un subproceso

def main():
    if len(sys.argv) < 2:
        print("TRON CORE: Esperando comando...")
        print("Uso: despachador.py [explorar <query> | explorar_avanzado <query> | guardar <mensaje> | volver <pasos> | nube | notificar <mensaje> | docs <tema> | planificar_tareas <subcomando> ...]")
        sys.exit(1)

    comando = sys.argv[1]

    if comando == "guardar":
        msg = sys.argv[2] if len(sys.argv) > 2 else "Checkpoint TRON"
        print(crear_punto_restauracion(msg))
    
    elif comando == "volver":
        pasos = sys.argv[2] if len(sys.argv) > 2 else 1
        print(viajar_al_pasado(pasos))

    elif comando == "explorar":
        if len(sys.argv) < 3:
            print("TRON CORE: Explorar requiere un término de búsqueda.")
            sys.exit(1)
        query = " ".join(sys.argv[2:])
        
        # Este es un marcador de posición. El agente de IA (Gemini)
        # interceptará esto y usará su herramienta `google_web_search`.
        # La siguiente línea es una pseudo-llamada que el agente debe reemplazar.
        print(f"PSEUDO_LLAMADA: google_web_search(query='{query}')")

    elif comando == "explorar_avanzado":
        if len(sys.argv) < 3:
            print("TRON CORE: explorar_avanzado requiere un término de búsqueda.")
            sys.exit(1)
        query = " ".join(sys.argv[2:])
        print(busqueda_avanzada_google(query))
        
    elif comando == "procesar_urls":
        if len(sys.argv) < 3:
            print("TRON CORE: procesar_urls requiere una lista de URLs en formato JSON.")
            sys.exit(1)
        
        try:
            urls = json.loads(sys.argv[2])
            if not isinstance(urls, list):
                raise ValueError("El JSON debe ser una lista de URLs.")
        except (json.JSONDecodeError, ValueError) as e:
            print(f"Error: Argumento inválido. Se esperaba una lista de URLs en formato JSON. {e}")
            sys.exit(1)

        explorador_script = os.path.join(herramientas_dir, "explorador_web.py")
        cmd_list = ["python3", explorador_script] + urls
        
        resultado = subprocess.run(cmd_list, capture_output=True, text=True)
        
        if resultado.returncode == 0:
            print(resultado.stdout)
        else:
            print("Error al ejecutar explorador_web.py:")
            print(resultado.stderr)

    elif comando == "nube":
        print(respaldo_nube())

    elif comando == "notificar":
        msg = sys.argv[2] if len(sys.argv) > 2 else "Alerta de sistema TRON"
        print(enviar_notificacion(msg))

    elif comando == "docs":
        tema = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else None
        print(consultar_documentacion(tema))

    elif comando == "planificar_tareas":
        if len(sys.argv) < 3:
            print("TRON CORE: planificar_tareas requiere un subcomando.")
            print("Subcomandos: listar, analizar, marcar_fase, informe, actualizar, crear_estructura")
            sys.exit(1)

        planificador_script = os.path.join(herramientas_dir, "planificador_tareas.py")
        cmd_list = ["python3", planificador_script] + sys.argv[2:]

        resultado = subprocess.run(cmd_list, capture_output=True, text=True)

        if resultado.returncode == 0:
            print(resultado.stdout)
        else:
            print("Error al ejecutar planificador_tareas.py:")
            print(resultado.stderr)

    else:
        print(f"Comando desconocido: {comando}")
        sys.exit(1)

if __name__ == "__main__":
    main()
