#!/usr/bin/env python3
"""
Script para extraer endpoints esenciales de la API de PocketBase para operaciones CRUD
de datos y de esquema desde los archivos JSON de documentación.
"""

import json
import re
from pathlib import Path


def extract_data_crud_operations(docs_file):
    """
    Extrae operaciones CRUD para datos desde api-records.
    """
    with open(docs_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    api_records = data['content'].get('api-records', [])
    data_crud = {}

    for record in api_records:
        filename = record['filename']
        sections = record['content']['sections']
        
        for section in sections:
            if 'api_details' in section and section['api_details'].get('api_routes'):
                api_routes = section['api_details']['api_routes']
                for method in api_routes:
                    # Extract path from content if it contains the API route information
                    content = section.get('content', '')
                    
                    # Look for the path pattern in the content
                    path_match = re.search(r'/api/collections/[^\\s<\\n\\r"\\}]+', content)
                    
                    if path_match:
                        path = path_match.group(0)
                        # Clean up the path
                        path = re.sub(r'<code>[^<]+</code>', '{param}', path)
                        path = re.sub(r'\\s+', ' ', path)  # Replace multiple whitespaces with single space
                        path = path.replace('\\\\n', ' ').replace('\\\\t', ' ').strip()
                        
                        operation_name = filename.replace('.svelte', '')
                        key = f'{method}_{operation_name}'
                        data_crud[key] = {
                            'method': method,
                            'path': path,
                            'description': section.get('title', 'No description'),
                            'filename': filename,
                            'params': section['api_details'].get('path_params', []),
                            'query_params': section['api_details'].get('query_params', []),
                            'response_codes': section['api_details'].get('response_codes', []),
                            'code_examples': section['api_details'].get('code_examples', [])
                        }

    return data_crud


def extract_schema_crud_operations(docs_file):
    """
    Extrae operaciones CRUD para esquema desde api-collections.
    """
    with open(docs_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    api_collections = data['content'].get('api-collections', [])
    schema_crud = {}

    for record in api_collections:
        filename = record['filename']
        sections = record['content']['sections']
        
        for section in sections:
            if 'api_details' in section and section['api_details'].get('api_routes'):
                api_routes = section['api_details']['api_routes']
                for method in api_routes:
                    content = section.get('content', '')
                    
                    # Find the api-route div block and extract method and path from it
                    # Find the pattern <div class="api-route..."><strong>METHOD</strong><div class="content">PATH</div>
                    pattern = r'<div class="api-route[^>]*">[^<]*<strong[^>]*>' + method + r'</strong>[^<]*<div class="content">(/api/collections[^<]*)</div>'
                    matches = re.findall(pattern, content)
                    
                    for path in matches:
                        # Clean up the path
                        path = re.sub(r'<[^>]+>', '', path).strip()
                        
                        operation_name = filename.replace('.svelte', '')
                        key = f'{method}_{operation_name}'
                        
                        schema_crud[key] = {
                            'method': method,
                            'path': path,
                            'description': section.get('title', 'No description'),
                            'filename': filename,
                            'params': section['api_details'].get('path_params', []),
                            'query_params': section['api_details'].get('query_params', []),
                            'response_codes': section['api_details'].get('response_codes', []),
                            'code_examples': section['api_details'].get('code_examples', [])
                        }

    return schema_crud


def main():
    """
    Función principal que ejecuta la extracción de endpoints API.
    """
    print("Extrayendo endpoints API esenciales de PocketBase...")
    
    # Ruta al archivo de documentación
    docs_file = "pocketbase_api_documentation_new.json"
    
    # Extraer operaciones CRUD para datos
    print("Extrayendo operaciones CRUD para datos...")
    data_crud = extract_data_crud_operations(docs_file)
    print(f"Encontradas {len(data_crud)} operaciones CRUD para datos")
    
    # Extraer operaciones CRUD para esquema
    print("Extrayendo operaciones CRUD para esquema...")
    schema_crud = extract_schema_crud_operations(docs_file)
    print(f"Encontradas {len(schema_crud)} operaciones CRUD para esquema")
    
    # Guardar operaciones CRUD para datos
    with open('data_crud.json', 'w', encoding='utf-8') as f:
        json.dump(data_crud, f, indent=2, ensure_ascii=False)
    print("Operaciones CRUD para datos guardadas en data_crud.json")
    
    # Guardar operaciones CRUD para esquema
    with open('schema_crud.json', 'w', encoding='utf-8') as f:
        json.dump(schema_crud, f, indent=2, ensure_ascii=False)
    print("Operaciones CRUD para esquema guardadas en schema_crud.json")
    
    # Mostrar resumen
    print("\\nResumen de operaciones encontradas:")
    print(f"- Operaciones CRUD para datos: {len(data_crud)}")
    print(f"- Operaciones CRUD para esquema: {len(schema_crud)}")
    print(f"- Total operaciones: {len(data_crud) + len(schema_crud)}")
    
    # Mostrar ejemplo de cada tipo
    print("\\nEjemplos de operaciones CRUD para datos:")
    for key, value in list(data_crud.items())[:3]:
        print(f"  {value['method']} {value['path']} - {key}")
    
    print("\\nEjemplos de operaciones CRUD para esquema:")
    for key, value in list(schema_crud.items())[:3]:
        print(f"  {value['method']} {value['path']} - {key}")


if __name__ == "__main__":
    main()