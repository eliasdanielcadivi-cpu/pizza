#!/usr/bin/env python3
"""
Script para descargar páginas específicas de la documentación de Cognee
relacionadas con configuración y proveedores.
"""

import requests
from bs4 import BeautifulSoup
import os
import time
import random
from urllib.parse import urljoin, urlparse, unquote
import sys

# --- CONFIGURACIÓN DE OBJETIVO ---
TARGET_URLS = [
    "https://docs.cognee.ai/setup-configuration/overview",
    "https://docs.cognee.ai/setup-configuration/embedding-providers",
    "https://docs.cognee.ai/setup-configuration/llm-providers",
    "https://docs.cognee.ai/setup-configuration/vector-stores",
    "https://docs.cognee.ai/getting-started/installation"
]

BASE_DOMAIN = "docs.cognee.ai"
OUTPUT_DIR = "../docs"

visited_urls = set()

class Colors:
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    CYAN = '\033[96m'
    ENDC = '\033[0m'
    HEADER = '\033[95m'

def log_paranoid(msg, type="INFO"):
    t = time.strftime("%H:%M:%S")
    if type == "MD_HUNT":
        print(f"{Colors.CYAN}[{t}] [TARGETING_MD]{Colors.ENDC} {msg}")
    elif type == "ALERT":
        print(f"{Colors.FAIL}[{t}] [WATCH_OUT]{Colors.ENDC} {msg}")
    elif type == "SUCCESS":
        print(f"{Colors.OKGREEN}[{t}] [ACQUIRED]{Colors.ENDC} {msg}")

def get_headers():
    return {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
        "Accept": "text/markdown, text/plain, */*", # Pedimos MD explícitamente
        "Referer": "https://docs.cognee.ai/"
    }

def download_file(url, is_md=False):
    """Intenta descargar el archivo, priorizando MD si se solicita."""
    try:
        time.sleep(random.uniform(0.5, 1.2)) # Sigilo
        res = requests.get(url, headers=get_headers(), timeout=10)

        if res.status_code == 200:
            # Analizar si realmente nos dio MD o nos engañó con HTML
            content_type = res.headers.get('Content-Type', '')

            # Construir ruta de guardado
            parsed = urlparse(url)
            path = unquote(parsed.path).lstrip('/')
            if not path or path.endswith('/'):
                path += "index"

            # Forzar extensión .md si estamos en modo MD_HUNT
            if is_md and not path.endswith('.md'):
                path += ".md"
            elif not is_md and 'text/html' in content_type and not path.endswith('.html'):
                path += ".html"

            local_path = os.path.join(OUTPUT_DIR, path)
            os.makedirs(os.path.dirname(local_path), exist_ok=True)

            with open(local_path, "wb") as f:
                f.write(res.content)

            log_paranoid(f"Escrito: {local_path} | Size: {len(res.content)}b", "SUCCESS")
            return res.text if 'text/html' in content_type else None
        else:
            log_paranoid(f"Fallo en nodo {url} (Status {res.status_code})", "ALERT")
            return None
    except Exception as e:
        log_paranoid(f"Error en descarga: {e}", "ALERT")
        return None

def download_specific_page(url):
    """Descarga una página específica de la documentación de Cognee usando la táctica MD_SWITCH."""
    if url in visited_urls:
        return True
    visited_urls.add(url)

    # --- TÁCTICA DE ENGAÑO (THE MD SWITCH) ---
    # Si la URL no termina en .md, intentamos "adivinar" si existe la versión .md
    if not url.endswith('.md') and not url.endswith('.png') and not url.endswith('.jpg'):
        md_url = url.rstrip('/') + ".md"
        log_paranoid(f"Probando transmutación a MD: {md_url}", "MD_HUNT")

        # Intentamos descargar el .md directamente
        # Si el servidor lo permite, lo bajamos. Si da 404, bajamos el HTML original.
        md_res = requests.head(md_url, headers=get_headers())
        if md_res.status_code == 200:
            download_file(md_url, is_md=True)
            # Aún necesitamos el HTML para posible procesamiento adicional
            download_file(url, is_md=False)
        else:
            log_paranoid(f"MD no disponible en este nodo, bajando estructura base.", "INFO")
            download_file(url, is_md=False)
    else:
        download_file(url, is_md=url.endswith('.md'))

    return True

def main():
    os.system('clear')
    print(f"{Colors.HEADER}--- DESCARGADOR ESPECÍFICO DE DOCUMENTACIÓN COGNEE ---{Colors.ENDC}")
    
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    
    print(f"{Colors.WARNING}Descargando páginas específicas de configuración de Cognee...{Colors.ENDC}")
    
    for url in TARGET_URLS:
        print(f"\nDescargando: {url}")
        success = download_specific_page(url)
        if not success:
            print(f"{Colors.FAIL}Error al descargar: {url}{Colors.ENDC}")
    
    print(f"\n{Colors.OKGREEN}Descarga completada.{Colors.ENDC}")

if __name__ == "__main__":
    main()