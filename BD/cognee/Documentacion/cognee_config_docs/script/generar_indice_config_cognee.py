#!/usr/bin/env python3
"""
Programa para analizar la estructura de documentación de configuración de Cognee
y generar un índice compacto en formato markdown.
"""

import os
from pathlib import Path


def get_all_directories_with_files(root_dir):
    """
    Encuentra todos los directorios que contienen archivos .md o .html.
    """
    all_dirs = []

    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Filtrar solo archivos .md y .html
        filtered_files = [f for f in filenames if f.endswith(('.md', '.html'))]
        if filtered_files:  # Si el directorio tiene archivos .md o .html
            all_dirs.append((dirpath, filtered_files))

    return all_dirs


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
    all_dirs = get_all_directories_with_files(root_dir)

    # Agrupar directorios por su estructura de padres
    structure_map = {}

    for dir_path, filenames in all_dirs:
        parent_parts = get_parent_structure(dir_path, root_path)

        # Crear clave con la ruta de directorios padres
        key = "/".join(parent_parts[:-1]) if len(parent_parts) > 1 else ""

        if key not in structure_map:
            structure_map[key] = []

        # Agregar directorio con sus archivos
        dir_info = {
            'path': dir_path,
            'dirname': parent_parts[-1] if parent_parts else os.path.basename(dir_path),
            'files': [f for f in filenames if f.endswith(('.md', '.html'))]  # Solo archivos .md y .html
        }
        structure_map[key].append(dir_info)

    # Generar contenido markdown
    markdown_content = "# Índice de Documentación de Configuración Cognee\n\n"

    # Ordenar claves para procesar jerárquicamente
    sorted_keys = sorted(structure_map.keys())

    for key in sorted_keys:
        # Para cada directorio en este nivel de estructura
        for dir_info in structure_map[key]:
            # Añadir la línea con la ruta y los archivos (sin duplicar la ruta como encabezado)
            # Eliminar duplicados manteniendo el orden
            unique_files = []
            seen = set()
            for f in dir_info['files']:
                file_stem = os.path.splitext(f)[0]
                if file_stem not in seen:
                    unique_files.append(file_stem)
                    seen.add(file_stem)

            files_str = ", ".join(unique_files)
            markdown_content += f"{dir_info['path']}; {files_str}\n\n"

    return markdown_content


def main():
    # Directorio de documentación de configuración de Cognee
    doc_dir = "/home/daniel/tron/programas/ProyectoPizza/BD/cognee/Documentacion/cognee_config_docs/docs"

    # Verificar que existe el directorio
    if not os.path.exists(doc_dir):
        print(f"Error: No se encontró el directorio de documentación: {doc_dir}")
        return

    # Generar el índice
    markdown_content = generate_markdown_index(doc_dir)

    # Guardar en archivo
    output_file = "/home/daniel/tron/programas/ProyectoPizza/BD/cognee/Documentacion/cognee_config_docs/indice_configuracion.md"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(markdown_content)

    print(f"Índice de documentación de configuración generado en: {output_file}")


if __name__ == "__main__":
    main()