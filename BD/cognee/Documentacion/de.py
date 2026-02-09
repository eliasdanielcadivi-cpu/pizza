import requests
from bs4 import BeautifulSoup
import os
import time
import random
from urllib.parse import urljoin, urlparse, unquote

# --- CONFIGURACIÓN DE OBJETIVO ---
TARGET_URL = "https://docs.cognee.ai/api-reference/"
BASE_DOMAIN = "docs.cognee.ai"
OUTPUT_DIR = "./cognee_md_vault"

class Colors:
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    CYAN = '\033[96m'
    ENDC = '\033[0m'
    HEADER = '\033[95m'

visited_urls = set()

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

def crawl(url):
    if url in visited_urls:
        return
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
            # Aún necesitamos el HTML para encontrar más enlaces
            html_content = download_file(url, is_md=False)
        else:
            log_paranoid(f"MD no disponible en este nodo, bajando estructura base.", "INFO")
            html_content = download_file(url, is_md=False)
    else:
        html_content = download_file(url, is_md=url.endswith('.md'))

    # Extraer nuevos enlaces del HTML para seguir la cadena
    if html_content:
        soup = BeautifulSoup(html_content, "html.parser")
        for a in soup.find_all("a", href=True):
            next_url = urljoin(url, a["href"])
            p_next = urlparse(next_url)
            
            # Mantenerse en el perímetro
            if p_next.netloc == BASE_DOMAIN and TARGET_URL in next_url:
                clean_url = next_url.split('#')[0].split('?')[0]
                crawl(clean_url)

if __name__ == "__main__":
    os.system('clear')
    print(f"{Colors.HEADER}--- COGNEE MD-EXTRACTOR DEPLOYED ---{Colors.ENDC}")
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    crawl(TARGET_URL)
