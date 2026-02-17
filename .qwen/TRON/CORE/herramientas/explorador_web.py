#!/usr/bin/env python3
import trafilatura
import sys
import json

def otear_horizonte(urls):
    """Destila la información de una lista de URLs."""
    hallazgos = []
    for url in urls:
        try:
            descarga = trafilatura.fetch_url(url)
            # Extraer solo el texto relevante (destilado)
            texto_puro = trafilatura.extract(descarga, include_comments=False)
            if texto_puro:
                hallazgos.append({"url": url, "content": texto_puro})
        except Exception as e:
            # En lugar de fallar silenciosamente, registramos el error
            hallazgos.append({"url": url, "error": str(e)})
            continue
    
    return hallazgos

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 explorador_web.py <url1> <url2> ...")
        sys.exit(1)
    
    urls_a_procesar = sys.argv[1:]
    resultados = otear_horizonte(urls_a_procesar)
    
    # Guardamos los resultados en el archivo JSON especificado por el despachador
    output_path = "TRON/resultados/web/explorador_web_resultados.json"
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(resultados, f, ensure_ascii=False, indent=4)
        print(f"🌍 Resultados de la exploración guardados en {output_path}")
    except Exception as e:
        print(f"Error al guardar resultados: {e}", file=sys.stderr)
        sys.exit(1)