#!/usr/bin/env python3
"""
Script para extraer la documentación de la API de PocketBase de los archivos Svelte
y estructurarla en un JSON legible para humanos y IA.
"""

import os
import re
import json
from pathlib import Path
from bs4 import BeautifulSoup
import markdown2


def extract_svelte_content(file_path):
    """
    Extrae el contenido de un archivo Svelte y lo convierte a un formato estructurado.
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extraer los componentes importados del script
    imports_match = re.search(r'<script>(.*?)</script>', content, re.DOTALL)
    script_content = imports_match.group(1) if imports_match else ''
    
    # Buscar componentes importados
    imported_components = re.findall(r'import (\w+) from ["\']([^"\']+)["\']', script_content)
    
    # Extraer el contenido HTML del template
    template_content = content
    if imports_match:
        template_content = content.replace(imports_match.group(0), '')
    
    # Remover comentarios Svelte
    template_content = re.sub(r'<!--.*?-->', '', template_content, flags=re.DOTALL)
    
    # Remover bloques de lógica de Svelte, manteniendo el contenido visible
    # Procesar cada sección de componente individual
    soup = BeautifulSoup(template_content, 'html.parser')
    
    # Extraer secciones relevantes
    sections = []
    
    # Buscar headings como Accordion titles
    for accordion in soup.find_all(['Accordion', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
        section = {}
        if accordion.get('title'):
            section['title'] = accordion.get('title')
        elif accordion.name.startswith('h'):
            section['title'] = accordion.get_text(strip=True)
        
        # Extraer contenido de la sección
        content_div = accordion.find_next_sibling()
        if content_div:
            section['content'] = content_div.get_text(strip=True)
        
        if section:
            sections.append(section)
    
    # Procesar contenido HTML para extraer más estructura
    soup = BeautifulSoup(template_content, 'html.parser')
    
    # Extraer headings y contenido asociado
    current_section = None
    structured_content = []
    
    for element in soup.descendants:
        if element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            if current_section:
                structured_content.append(current_section)
            
            current_section = {
                'title': element.get_text(strip=True),
                'type': element.name,
                'content': '',
                'code_blocks': [],
                'tables': [],
                'api_details': []
            }
        elif element.name == 'p':
            if current_section:
                current_section['content'] += ' ' + element.get_text(strip=True)
        elif element.name == 'code' and element.get_text(strip=True):
            if current_section:
                current_section['code_blocks'].append(element.get_text(strip=True))
        elif element.name == 'pre' or (element.name == 'CodeBlock' and element.get('content')):
            if current_section:
                code_content = element.get('content', element.get_text(strip=True))
                current_section['code_blocks'].append(code_content)
        elif element.name == 'table':
            if current_section:
                table_data = extract_table_data(element)
                current_section['tables'].append(table_data)
    
    if current_section:
        structured_content.append(current_section)
    
    return {
        'file_path': str(file_path),
        'imported_components': imported_components,
        'sections': sections,
        'structured_content': structured_content
    }


def extract_table_data(table_element):
    """
    Extrae datos de una tabla HTML.
    """
    table_data = {
        'headers': [],
        'rows': []
    }
    
    # Extraer encabezados
    headers = table_element.find('thead')
    if headers:
        header_row = headers.find('tr')
        if header_row:
            for th in header_row.find_all(['th', 'td']):
                table_data['headers'].append(th.get_text(strip=True))
    
    # Extraer filas
    tbody = table_element.find('tbody') or table_element
    for tr in tbody.find_all('tr'):
        row = []
        for td in tr.find_all(['td', 'th']):
            row.append(td.get_text(strip=True))
        if row:
            table_data['rows'].append(row)
    
    return table_data


def extract_api_docs_from_svelte_files(docs_path):
    """
    Extrae la documentación de todos los archivos Svelte en el directorio docs.
    """
    api_docs = {
        'introduction': [],
        'web_api': [],
        'go_sdk': [],
        'js_sdk': [],
        'production': []
    }
    
    # Recorrer directorios para categorizar
    for root, dirs, files in os.walk(docs_path):
        for file in files:
            if file.endswith('.svelte'):
                file_path = os.path.join(root, file)
                
                # Analizar la ruta para determinar la categoría
                rel_path = os.path.relpath(file_path, docs_path)
                category = categorize_path(rel_path)
                
                # Extraer contenido
                content = extract_svelte_content(file_path)
                
                # Añadir a la categoría correspondiente
                api_docs[category].append({
                    'path': rel_path,
                    'content': content
                })
    
    return api_docs


def categorize_path(path):
    """
    Categoriza una ruta de archivo según el directorio principal.
    """
    path_parts = path.split(os.sep)
    if len(path_parts) > 0:
        first_dir = path_parts[0]
        if first_dir.startswith('api-'):
            return 'web_api'
        elif first_dir.startswith('go-'):
            return 'go_sdk'
        elif first_dir.startswith('js-'):
            return 'js_sdk'
        elif first_dir in ['authentication', 'collections', 'files-handling', 'working-with-relations', 
                          'how-to-use', 'use-as-framework']:
            return 'introduction'
        elif first_dir == 'going-to-production':
            return 'production'
    
    return 'introduction'  # categoría por defecto


def extract_api_details_from_content(content):
    """
    Extrae detalles específicos de API como rutas, parámetros, códigos de respuesta, etc.
    """
    # Buscar patrones comunes de API
    details = {}
    
    # Buscar rutas de API
    api_routes = re.findall(r'GET|POST|PUT|DELETE|PATCH.*?/api/[^`"\n]+', content)
    details['api_routes'] = [route.strip() for route in api_routes]
    
    # Buscar parámetros de ruta
    path_params = re.findall(r'<code>(\w+)</code>.*?ID or name|path parameter', content, re.IGNORECASE)
    details['path_params'] = path_params
    
    # Buscar parámetros de query
    query_params = re.findall(r'(?:id="query-|<td id="query-)([^"]+)', content)
    details['query_params'] = query_params
    
    # Buscar códigos de respuesta
    response_codes = re.findall(r'"code":\s*(\d+)|code:\s*(\d+)|Status:\s*(\d+)', content)
    response_codes = [code for codes in response_codes for code in codes if code]
    details['response_codes'] = list(set(response_codes))
    
    # Buscar bloques de código
    code_blocks = re.findall(r'```(?:\w+)?\n(.*?)```|content=\{(.*?)\}|CodeBlock.*?content="(.*?)"', content, re.DOTALL)
    details['code_examples'] = []
    for block in code_blocks:
        code = block[0] if block[0] else (block[1] if block[1] else block[2])
        if code.strip():
            details['code_examples'].append(code.strip())
    
    return details


def process_svelte_file_for_api_docs(file_path):
    """
    Procesa un archivo Svelte específico para extraer documentación de API estructurada.
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extraer el contenido del script
    script_match = re.search(r'<script>(.*?)</script>', content, re.DOTALL)
    script_content = script_match.group(1) if script_match else ''

    # Extraer contenido del template
    template_content = content
    if script_match:
        template_content = content.replace(script_match.group(0), '')

    # Usar BeautifulSoup para analizar el contenido
    soup = BeautifulSoup(template_content, 'html.parser')

    # Extraer secciones de acordeones (Accordion components)
    sections = []

    # Buscar componentes Accordion
    for accordion in soup.find_all(lambda tag: tag.name == 'Accordion' or
                                   (tag.name and 'Accordion' in tag.get('class', [])) or
                                   (tag.name == 'h6' and 'API details' in tag.get_text())):
        section = {}

        # Extraer título del acordeón
        if accordion.name == 'Accordion':
            section['title'] = accordion.get('title', 'Untitled Section')
        elif accordion.name == 'h6' and 'API details' in accordion.get_text():
            section['title'] = accordion.get_text(strip=True)

        # Extraer el cuerpo del acordeón
        content_elements = []

        # Caso especial para los componentes de API Records que tienen estructura específica
        if 'List.svelte' in file_path or 'Create.svelte' in file_path or 'Update.svelte' in file_path:
            # Extraer contenido específico de API records
            for element in accordion.next_siblings:
                if element.name and element.name.startswith('h'):
                    break
                if element.name and element.string:
                    content_elements.append(element.get_text(strip=True))
                elif hasattr(element, 'contents'):
                    content_elements.append(str(element))

        # Buscar contenido relacionado
        for p in accordion.find_all('p'):
            content_elements.append(p.get_text(strip=True))

        # Extraer bloques de código
        code_blocks = []
        for code_block in accordion.find_all(['CodeBlock', 'CodeTabs', 'pre']):
            if code_block.get('content'):
                code_blocks.append(code_block.get('content'))
            elif code_block.find('code'):
                code_blocks.append(code_block.find('code').get_text(strip=True))
            else:
                code_blocks.append(code_block.get_text(strip=True))

        # Extraer tablas (parámetros de API)
        tables_data = []
        for table in accordion.find_all('table'):
            table_data = extract_table_data(table)
            tables_data.append(table_data)

        # Guardar la información
        section['content'] = ' '.join(content_elements)
        section['code_blocks'] = code_blocks
        section['tables'] = tables_data
        section['api_details'] = extract_api_details_from_content(' '.join(content_elements))

        if section.get('title'):
            sections.append(section)

    # Buscar otros tipos de secciones (HeadingLink, otros headings)
    for heading in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'HeadingLink']):
        title = heading.get('title') or heading.get_text(strip=True)

        # Encontrar el contenido siguiente
        content_parts = []

        # Buscar el siguiente hermano o descendientes
        next_elem = heading.next_sibling
        while next_elem and len(content_parts) < 10:  # Limitar para evitar demasiado contenido
            if hasattr(next_elem, 'name') and next_elem.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
                break
            if hasattr(next_elem, 'get_text'):
                text = next_elem.get_text(strip=True)
                if text:
                    content_parts.append(text)
            next_elem = next_elem.next_sibling

        if title and content_parts:
            section = {
                'title': title,
                'content': ' '.join(content_parts),
                'code_blocks': [],
                'tables': [],
                'api_details': extract_api_details_from_content(' '.join(content_parts))
            }

            # Extraer código y tablas para esta sección
            for elem in soup.find_all(['CodeBlock', 'CodeTabs', 'pre']):
                if elem.get('content'):
                    section['code_blocks'].append(elem.get('content'))
                elif elem.find('code'):
                    section['code_blocks'].append(elem.find('code').get_text(strip=True))

            for table in soup.find_all('table'):
                section['tables'].append(extract_table_data(table))

            sections.append(section)

    # Extraer directamente las variables de respuesta si existen en el script
    response_matches = re.findall(r'const responses\s*=\s*\[(.*?)\];', script_content, re.DOTALL)
    if response_matches:
        for response_match in response_matches:
            # Extraer códigos de respuesta y cuerpos
            response_codes = re.findall(r"'?code'?\s*:\s*(\d+)", response_match)
            response_bodies = re.findall(r"'?body'?\s*:\s*`([^`]*)`", response_match)

            for i, (code, body) in enumerate(zip(response_codes, response_bodies)):
                sections.append({
                    'title': f'Response {code}',
                    'content': f'API Response code {code}: {body.strip()}',
                    'code_blocks': [body.strip()],
                    'tables': [],
                    'api_details': {'response_codes': [code]}
                })

    return {
        'file_path': file_path,
        'sections': sections,
        'script_imports': re.findall(r'import (\w+) from ["\']([^"\']+)["\']', script_content)
    }


def build_documentation_tree(docs_dir):
    """
    Construye un árbol de documentación basado en los enlaces encontrados en doc_links.js
    y los archivos Svelte correspondientes.
    """
    # Esta función crearía una estructura jerárquica más completa
    # similar a la estructura encontrada en doc_links.js pero con el contenido real

    documentation_tree = {
        'title': 'PocketBase API Documentation',
        'version': '0.22.18',  # Usando la versión que mencionaste
        'menu_structure': load_menu_structure(),
        'content': {}
    }

    # Procesar cada subdirectorio en el directorio de documentación
    for item in os.listdir(docs_dir):
        item_path = os.path.join(docs_dir, item)
        if os.path.isdir(item_path):
            dir_name = item
            documentation_tree['content'][dir_name] = []

            # Procesar archivos .svelte en cada subdirectorio
            for file in os.listdir(item_path):
                if file.endswith('.svelte'):
                    svelte_path = os.path.join(item_path, file)

                    # Procesar el archivo de documentación
                    processed_content = process_svelte_file_for_api_docs(svelte_path)

                    documentation_tree['content'][dir_name].append({
                        'path': f"{dir_name}/{file}",
                        'directory': dir_name,
                        'filename': file,
                        'content': processed_content
                    })

    return documentation_tree


def load_menu_structure():
    """
    Carga la estructura de menú desde doc_links.js simulando lo que haría el código JavaScript.
    """
    # Esta es una representación en Python de la estructura que vimos en doc_links.js
    menu_structure = {
        'introduction': {
            'title': 'Introduction',
            'icon': 'ri-home-2-line',
            'children': [
                {'href': '/docs/how-to-use', 'title': 'How to use PocketBase'},
                {'href': '/docs/collections', 'title': 'Collections'},
                {'href': '/docs/api-rules-and-filters', 'title': 'API rules and filters'},
                {'href': '/docs/authentication', 'title': 'Authentication'},
                {'href': '/docs/files-handling', 'title': 'Files upload and handling'},
                {'href': '/docs/working-with-relations', 'title': 'Working with relations'},
                {'href': '/docs/use-as-framework', 'title': 'Extending PocketBase'}
            ]
        },
        'web_api': {
            'title': 'Web APIs reference',
            'icon': 'ri-file-list-2-line',
            'children': [
                {'href': '/docs/api-records', 'title': 'API Records'},
                {'href': '/docs/api-realtime', 'title': 'API Realtime'},
                {'href': '/docs/api-files', 'title': 'API Files'},
                {'href': '/docs/api-collections', 'title': 'API Collections'},
                {'href': '/docs/api-settings', 'title': 'API Settings'},
                {'href': '/docs/api-logs', 'title': 'API Logs'},
                {'href': '/docs/api-crons', 'title': 'API Crons'},
                {'href': '/docs/api-backups', 'title': 'API Backups'},
                {'href': '/docs/api-health', 'title': 'API Health'}
            ]
        },
        'go_sdk': {
            'title': 'Go SDK',
            'children': [
                {'href': '/docs/go-overview', 'title': 'Overview'},
                {'href': '/docs/go-event-hooks', 'title': 'Event hooks'},
                {'href': '/docs/go-routing', 'title': 'Routing'},
                {'href': '/docs/go-database', 'title': 'Database'},
                {'href': '/docs/go-records', 'title': 'Record operations'},
                {'href': '/docs/go-collections', 'title': 'Collection operations'},
                {'href': '/docs/go-migrations', 'title': 'Migrations'},
                {'href': '/docs/go-jobs-scheduling', 'title': 'Jobs scheduling'},
                {'href': '/docs/go-sending-emails', 'title': 'Sending emails'},
                {'href': '/docs/go-rendering-templates', 'title': 'Rendering templates'},
                {'href': '/docs/go-console-commands', 'title': 'Console commands'},
                {'href': '/docs/go-realtime', 'title': 'Realtime messaging'},
                {'href': '/docs/go-filesystem', 'title': 'Filesystem'},
                {'href': '/docs/go-logging', 'title': 'Logging'},
                {'href': '/docs/go-testing', 'title': 'Testing'},
                {'href': '/docs/go-miscellaneous', 'title': 'Miscellaneous'},
                {'href': '/docs/go-record-proxy', 'title': 'Record proxy'}
            ]
        },
        'js_sdk': {
            'title': 'JS SDK',
            'children': [
                {'href': '/docs/js-overview', 'title': 'Overview'},
                {'href': '/docs/js-event-hooks', 'title': 'Event hooks'},
                {'href': '/docs/js-routing', 'title': 'Routing'},
                {'href': '/docs/js-database', 'title': 'Database'},
                {'href': '/docs/js-records', 'title': 'Record operations'},
                {'href': '/docs/js-collections', 'title': 'Collection operations'},
                {'href': '/docs/js-migrations', 'title': 'Migrations'},
                {'href': '/docs/js-jobs-scheduling', 'title': 'Jobs scheduling'},
                {'href': '/docs/js-sending-emails', 'title': 'Sending emails'},
                {'href': '/docs/js-rendering-templates', 'title': 'Rendering templates'},
                {'href': '/docs/js-console-commands', 'title': 'Console commands'},
                {'href': '/docs/js-sending-http-requests', 'title': 'Sending HTTP requests'},
                {'href': '/docs/js-realtime', 'title': 'Realtime messaging'},
                {'href': '/docs/js-filesystem', 'title': 'Filesystem'},
                {'href': '/docs/js-logging', 'title': 'Logging'},
                {'href': '/jsvm/index.html', 'title': 'Types reference', 'target': '_blank'}
            ]
        },
        'production': {
            'title': 'Going to production',
            'href': '/docs/going-to-production',
            'icon': 'ri-check-double-line'
        }
    }
    
    return menu_structure


def process_old_docs(old_docs_path):
    """
    Procesa la documentación antigua que puede estar en formato HTML estático.
    """
    old_docs = {}
    
    for root, dirs, files in os.walk(old_docs_path):
        for file in files:
            if file.endswith('.html'):
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, old_docs_path)
                
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Extraer el título de la página
                title_match = re.search(r'<title>(.*?)</title>|<h1[^>]*>(.*?)</h1>', content, re.IGNORECASE)
                title = title_match.group(1) if title_match.group(1) else title_match.group(2) if title_match.group(2) else "Untitled"
                
                # Extraer contenido principal (simplificado)
                soup = BeautifulSoup(content, 'html.parser')
                
                # Remover scripts y estilos
                for script in soup(["script", "style"]):
                    script.decompose()
                
                # Extraer texto
                text_content = soup.get_text()
                
                old_docs[rel_path] = {
                    'title': title,
                    'content': text_content,
                    'full_html': content
                }
    
    return old_docs


def main():
    """
    Función principal que coordina la extracción de la documentación.
    """
    print("Extrayendo documentación de PocketBase...")

    # Ruta al directorio de documentación actual
    current_docs_path = Path("src/routes/(app)/docs")
    old_docs_path = Path("static/old/docs")

    # Construir la estructura de documentación para la nueva documentación
    print("Procesando nueva documentación...")
    new_docs_tree = build_documentation_tree(current_docs_path)

    # Procesar documentación antigua si existe
    if old_docs_path.exists():
        print("Procesando documentación antigua...")
        old_docs = process_old_docs(old_docs_path)

        # Guardar la documentación antigua en un archivo separado
        old_output_file = "pocketbase_api_documentation_old.json"
        with open(old_output_file, 'w', encoding='utf-8') as f:
            json.dump({
                'title': 'PocketBase Old API Documentation',
                'version': 'Legacy Version',
                'content': old_docs
            }, f, ensure_ascii=False, indent=2)
        print(f"Documentación antigua extraída y guardada en {old_output_file}")

        # Agregar documentación antigua al árbol completo
        new_docs_tree['old_content'] = old_docs
        print(f"Se encontraron {len(old_docs)} páginas de documentación antigua")
    else:
        print("No se encontró documentación antigua.")

    # Guardar la nueva documentación en un archivo separado
    new_output_file = "pocketbase_api_documentation_new.json"
    with open(new_output_file, 'w', encoding='utf-8') as f:
        # Crear versión solo con la nueva documentación
        new_docs_only = {
            'title': new_docs_tree.get('title', 'PocketBase New API Documentation'),
            'version': new_docs_tree.get('version', 'New Version'),
            'menu_structure': new_docs_tree.get('menu_structure', {}),
            'content': new_docs_tree.get('content', {})
        }
        json.dump(new_docs_only, f, ensure_ascii=False, indent=2)

    print(f"Nueva documentación extraída y guardada en {new_output_file}")
    print(f"Se procesaron {len(new_docs_tree['content'])} secciones principales de nueva documentación")

    # Guardar la estructura completa (nueva + antigua) en el archivo original
    full_output_file = "pocketbase_api_documentation.json"
    with open(full_output_file, 'w', encoding='utf-8') as f:
        json.dump(new_docs_tree, f, ensure_ascii=False, indent=2)

    print(f"Documentación completa guardada en {full_output_file}")


if __name__ == "__main__":
    main()