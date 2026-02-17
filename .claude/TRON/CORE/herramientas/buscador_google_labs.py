#!/usr/bin/env python3
import requests
from bs4 import BeautifulSoup
import sys
import json
import urllib.parse

# Headers para simular un navegador real y evitar bloqueos 403 básicos
HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "es-ES,es;q=0.9,en;q=0.8",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
}

def busqueda_avanzada_google(query, num_resultados=5):
    """
    Realiza una búsqueda en Google y extrae los resultados orgánicos.
    """
    params = {
        "q": query,
        "num": num_resultados + 2,  # Pedimos más para compensar posibles anuncios/mapas
        "hl": "es",
        "filter": "0" # No filtrar resultados duplicados
    }
    
    url = "https://www.google.com/search"
    
    try:
        res = requests.get(url, headers=HEADERS, params=params, timeout=10)
        res.raise_for_status()
        
        soup = BeautifulSoup(res.text, "html.parser")
        resultados = []
        
        # Selector más robusto para los bloques de resultados orgánicos
        for g in soup.find_all('div', class_='g'):
            if len(resultados) >= num_resultados:
                break
            
            # Buscamos el título dentro de un h3
            h3 = g.find('h3')
            # Buscamos el link, que está en un 'a' dentro del mismo bloque
            link_tag = g.find('a')
            # El snippet suele estar en un div con un style específico
            snippet_tag = g.find('div', style="-webkit-line-clamp:2") or g.find('div', style="-webkit-line-clamp:3")

            if h3 and link_tag and link_tag.get('href'):
                link = link_tag['href']
                
                # Limpieza de URLs de redirección de Google
                if link.startswith("/url?q="):
                    try:
                        link = urllib.parse.parse_qs(urllib.parse.urlparse(link).query)['q'][0]
                    except (KeyError, IndexError):
                        # Si falla el parseo, usamos el link sucio
                        pass

                resultados.append({
                    "titulo": h3.get_text(),
                    "link": link,
                    "resumen": snippet_tag.get_text() if snippet_tag else "Sin resumen disponible."
                })
                
        return json.dumps(resultados, ensure_ascii=False, indent=2)

    except requests.exceptions.RequestException as e:
        return json.dumps({"error": f"Error de conexión: {e}"}, ensure_ascii=False, indent=2)
    except Exception as e:
        return json.dumps({"error": f"Error inesperado: {e}"}, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Falta la consulta de búsqueda."}, ensure_ascii=False, indent=2))
        sys.exit(1)
    
    consulta = " ".join(sys.argv[1:])
    print(busqueda_avanzada_google(consulta))
