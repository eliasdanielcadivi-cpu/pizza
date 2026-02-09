#!/usr/bin/env python3
"""
Programa para analizar la estructura de documentación de Qdrant
y generar un índice compacto en formato markdown.
"""

import os
from pathlib import Path


def get_leaf_directories_with_files(root_dir):
    """
    Encuentra directorios que no tienen subdirectorios pero sí contienen archivos.
    Estos serán nuestros párrafos finales.
    """
    leaf_dirs = []
    
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Si no tiene subdirectorios pero tiene archivos, es un directorio hoja
        if not dirnames and filenames:
            leaf_dirs.append((dirpath, filenames))
    
    return leaf_dirs


def get_parent_structure(dir_path, root_path):
    """
    Obtiene la estructura de directorios padres para crear encabezados jerárquicos.
    """
    path_parts = Path(dir_path).relative_to(root_path).parts
    return path_parts


def generate_markdown_index(root_dir):
    """
    Genera un archivo markdown con la estructura de documentación.
    """
    root_path = Path(root_dir)
    leaf_dirs = get_leaf_directories_with_files(root_dir)
    
    # Agrupar directorios por su estructura de padres
    structure_map = {}
    
    for dir_path, filenames in leaf_dirs:
        parent_parts = get_parent_structure(dir_path, root_path)
        
        # Crear clave con la ruta de directorios padres
        key = "/".join(parent_parts[:-1]) if len(parent_parts) > 1 else ""
        
        if key not in structure_map:
            structure_map[key] = []
        
        # Agregar directorio hoja con sus archivos
        leaf_info = {
            'path': dir_path,
            'dirname': parent_parts[-1] if parent_parts else os.path.basename(dir_path),
            'files': [f for f in filenames if f.endswith('.md')]  # Solo archivos .md
        }
        structure_map[key].append(leaf_info)
    
    # Generar contenido markdown
    markdown_content = "# Índice de Documentación Qdrant\n\n"

    # Ordenar claves para procesar jerárquicamente
    sorted_keys = sorted(structure_map.keys())

    for key in sorted_keys:
        # Para cada directorio hoja en este nivel de estructura
        for leaf_info in structure_map[key]:
            # Añadir la línea con la ruta y los archivos (sin duplicar la ruta como encabezado)
            files_str = ", ".join([os.path.splitext(f)[0] for f in leaf_info['files']])
            markdown_content += f"{leaf_info['path']}; {files_str}\n\n"

    return markdown_content


def main():
    # Directorio de documentación principal
    doc_dir = "/home/daniel/tron/programas/ProyectoPizza/BD/qdrant/Documentacion/raw/qdrant-landingtrab/content/documentation"
    
    # Verificar que existe el directorio
    if not os.path.exists(doc_dir):
        print(f"Error: No se encontró el directorio de documentación: {doc_dir}")
        return
    
    # Generar el índice
    markdown_content = generate_markdown_index(doc_dir)
    
    # Guardar en archivo
    output_file = "/home/daniel/tron/programas/ProyectoPizza/BD/qdrant/Documentacion/raw/indice_documentacion.md"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    
    print(f"Índice de documentación generado en: {output_file}")


if __name__ == "__main__":
    main()