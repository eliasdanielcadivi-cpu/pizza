#!/usr/bin/env python3
"""
Script definitivo para descargar TODA la documentación de docs.cognee.ai,
aplicando la "Táctica MD Switch" de forma recursiva.
"""

import requests
from bs4 import BeautifulSoup
import os
import time
import random
from urllib.parse import urljoin, urlparse, unquote
from collections import deque

# --- CONFIGURACIÓN DE OBJETIVO ---
START_URLS = [
    "https://docs.cognee.ai/api-reference/introduction",
    "https://docs.cognee.ai/setup-configuration/overview",
    "https://docs.cognee.ai/getting-started/installation"
]
BASE_DOMAIN = "docs.cognee.ai"
OUTPUT_DIR = "/home/daniel/tron/programas/ProyectoPizza/BD/cognee/Documentacion/definitiva"

# --- UTILIDADES Y LOGGING ---
class Colors:
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    CYAN = '\033[96m'
    BLUE = '\033[94m'
    ENDC = '\033[0m'
    HEADER = '\033[95m'

visited_urls = set()
queue = deque()

def log(msg, type="INFO"):
    t = time.strftime("%H:%M:%S")
    color_map = {
        "INFO": Colors.BLUE,
        "MD_HUNT": Colors.CYAN,
        "ALERT": Colors.FAIL,
        "SUCCESS": Colors.OKGREEN,
        "WARN": Colors.WARNING,
        "HEADER": Colors.HEADER
    }
    print(f"{color_map.get(type, Colors.ENDC)}[{t}] [{type}] {msg}{Colors.ENDC}")

def get_headers():
    return {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,text/markdown,*/*;q=0.8",
        "Referer": "https://docs.cognee.ai/"
    }

# --- LÓGICA DE DESCARGA Y CRAWLING ---
def save_file(url, content, is_md=False):
    """Guarda el contenido en la ruta de archivo correcta."""
    try:
        parsed = urlparse(url)
        path = unquote(parsed.path).lstrip('/')
        
        # Asegurar que el path base no termine en /
        if not path or path.endswith('/'):
            path += "index"

        # Construir la ruta final
        if is_md:
            # Si es MD, asegurar que la extensión sea .md
            base, _ = os.path.splitext(path)
            local_path = os.path.join(OUTPUT_DIR, base + ".md")
        else:
            # Si es HTML, asegurar que sea .html
            base, _ = os.path.splitext(path)
            local_path = os.path.join(OUTPUT_DIR, base + ".html")

        os.makedirs(os.path.dirname(local_path), exist_ok=True)
        
        with open(local_path, "wb") as f:
            f.write(content)
        
        log(f"Guardado: {local_path} | Tamaño: {len(content)}b", "SUCCESS")
    except Exception as e:
        log(f"Error al guardar {url}: {e}", "ALERT")

def process_url(url):
    """Procesa una URL: aplica 'MD Switch', descarga y busca nuevos enlaces."""
    if url in visited_urls:
        return
    visited_urls.add(url)
    log(f"Procesando: {url}", "INFO")

    html_content_to_parse = None
    time.sleep(random.uniform(0.4, 1.0)) # Ser amable con el servidor

    # --- TÁCTICA MD SWITCH ---
    is_asset = any(url.endswith(ext) for ext in ['.png', '.jpg', '.jpeg', '.gif', '.svg'])
    if not is_asset:
        md_url = url.rstrip('/') + ".md"
        try:
            md_res = requests.head(md_url, headers=get_headers(), timeout=8, allow_redirects=True)
            if md_res.status_code == 200:
                log(f"Versión .md encontrada en {md_url}", "MD_HUNT")
                md_content_res = requests.get(md_url, headers=get_headers(), timeout=10)
                if md_content_res.status_code == 200:
                    save_file(md_url, md_content_res.content, is_md=True)
            else:
                log(f"Versión .md no disponible (status: {md_res.status_code})", "WARN")
        except requests.RequestException as e:
            log(f"HEAD request para .md falló: {e}", "ALERT")

    # --- Descargar HTML para buscar más enlaces ---
    try:
        res = requests.get(url, headers=get_headers(), timeout=10)
        if res.status_code == 200:
            content_type = res.headers.get('Content-Type', '')
            if 'text/html' in content_type:
                html_content_to_parse = res.content
                # No guardamos el HTML para mantener limpia la carpeta final, solo el MD
                # Si se quisiera, la siguiente línea lo haría:
                # save_file(url, res.content, is_md=False)
            elif not is_asset:
                # Guardar otros tipos de archivos (si no son assets ya manejados)
                save_file(url, res.content, is_md=False)
        else:
            log(f"Fallo en GET {url} (Status {res.status_code})", "ALERT")
            return # No continuar si la página principal falla
    except requests.RequestException as e:
        log(f"GET request para HTML falló: {e}", "ALERT")
        return

    # --- Parsear HTML y encontrar nuevos enlaces ---
    if html_content_to_parse:
        soup = BeautifulSoup(html_content_to_parse, "html.parser")
        links_found = 0
        for a in soup.find_all("a", href=True):
            next_url = urljoin(url, a["href"])
            p_next = urlparse(next_url)
            
            clean_url = p_next._replace(query="", fragment="").geturl()

            if p_next.netloc == BASE_DOMAIN and clean_url not in visited_urls and clean_url not in queue:
                queue.append(clean_url)
                links_found += 1
        log(f"Añadidos {links_found} nuevos enlaces a la cola.", "INFO")

def main():
    os.system('clear')
    log("--- INICIANDO DESCARGADOR DEFINITIVO DE DOCUMENTACIÓN COGNEE ---", "HEADER")
    
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    
    # Añadir las URLs iniciales a la cola
    for start_url in START_URLS:
        queue.append(start_url)
        
    log(f"Directorio de salida: {OUTPUT_DIR}", "INFO")
    log(f"URLs iniciales en cola: {len(queue)}", "INFO")
    
    # Iniciar el proceso de crawling
    while queue:
        current_url = queue.popleft()
        process_url(current_url)
        
    log(f"--- PROCESO DE CRAWLING COMPLETADO ---", "HEADER")
    log(f"Total de URLs únicas visitadas: {len(visited_urls)}", "SUCCESS")

if __name__ == "__main__":
    main()
