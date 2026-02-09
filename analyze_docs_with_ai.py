#!/usr/bin/env python3
"""
Documentation Analysis Script with AI Integration

This script analyzes documentation files using AI CLI tools (gemini or qwen)
and appends the analysis to the end of each document. It can process a single
document passed as a command-line argument or iterate through all documents
listed in the documentation_paths.json file.
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# Constants and variables defined at the beginning of the document
TARGET_DOCUMENT_PATH = "/home/daniel/tron/programas/ProyectoPizza/CRONOLOGIA-EVOLUTIVA-DEL-PROYECTO.md"
DEFAULT_JSON_PATH = "/home/daniel/tron/programas/ProyectoPizza/documentation_paths.json"


def get_cli_choice():
    """Prompt user to choose between gemini and qwen CLI tools."""
    print("Herramientas de IA disponibles:")
    print("1. gemini")
    print("2. qwen")

    while True:
        choice = input("Elige la herramienta de IA (1 para gemini, 2 para qwen) [predeterminado: 1]: ").strip()

        if choice == "" or choice == "1":
            return "gemini"
        elif choice == "2":
            return "qwen"
        else:
            print("Elección inválida. Ingresa 1 para gemini o 2 para qwen.")


def run_ai_analysis(cli_tool, document_path):
    """Run AI analysis on the specified document using the chosen CLI tool."""
    try:
        # Prepare the prompt for the AI with stronger directives
        prompt = f"""
        ANALIZA EXCLUSIVAMENTE el siguiente archivo de documentación y proporciona SOLO el análisis estructurado solicitado. NO proporciones introducciones como "I'll analyze..." o pensamientos preliminares.

        Documento: {document_path}

        IMPORTANTE: Responde EXCLUSIVAMENTE en español y en el formato estructurado que se solicita.

        FORMATO OBLIGATORIO - Proporciona TU RESPUESTA DIRECTAMENTE en este formato estructurado con las siguientes secciones:
        1. Resumen del Documento
        2. Conceptos Técnicos Clave
        3. Elementos Arquitectónicos
        4. Detalles de Implementación
        5. Ideas Importantes o Recomendaciones
        6. 30 palabras clave en orden de importancia y pertinencia al documento, separadas por comas.

        ¡NO INCLUYAS FRASES COMO "I'll analyze the documentation file..." o "Let me read the file first!"!
        ¡COMIENZA DIRECTAMENTE CON EL ANÁLISIS ESTRUCTURADO!
        """

        # Prepare the command to run the AI CLI tool with JSON output format if available
        if cli_tool == "qwen":
            cmd = [cli_tool, "-p", prompt, "--output-format", "json"]
        else:
            cmd = [cli_tool, "-p", prompt]

        print(f"Ejecutando análisis de IA usando {cli_tool}...")
        print(f"Comando: {' '.join(cmd)}")

        # Execute the AI CLI command
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=480  # 8-minute timeout
        )

        if result.returncode != 0:
            print(f"Error ejecutando {cli_tool}: {result.stderr}")
            return None

        output_text = result.stdout.strip()

        # Additional paranoid debugging
        print(f"Salida cruda del LLM: {repr(output_text[:200])}...")  # First 200 chars

        # Check if the response starts with unwanted phrases
        if output_text.lower().startswith(("i'll analyze", "i will analyze", "voy a analizar", "let me")):
            print("Advertencia: El LLM respondió con introducción no deseada, intentando parsear de todas formas...")
            # Try to find the actual analysis part
            sections = ["1. resumen del documento", "2. conceptos técnicos clave", "3. elementos arquitectónicos",
                       "4. detalles de implementación", "5. ideas importantes", "6. palabras clave"]

            for section in sections:
                pos = output_text.lower().find(section)
                if pos != -1:
                    output_text = output_text[pos:]
                    print(f"Parseado: encontrado inicio de análisis en posición {pos}")
                    break

        return output_text

    except subprocess.TimeoutExpired:
        print(f"Tiempo de espera agotado al ejecutar {cli_tool}")
        return None
    except Exception as e:
        print(f"Error ejecutando análisis de IA: {str(e)}")
        return None


def get_file_size(filepath):
    """Get the size of a file in bytes."""
    try:
        return os.path.getsize(filepath)
    except OSError:
        return -1


def get_file_mod_time(filepath):
    """Get the modification time of a file."""
    try:
        return os.path.getmtime(filepath)
    except OSError:
        return -1


def append_analysis_to_document(target_document_path, source_document_path, analysis):
    """Append the AI analysis to the end of the target document."""
    try:
        # Get initial file size and modification time
        initial_size = get_file_size(target_document_path)
        initial_mod_time = get_file_mod_time(target_document_path)

        # Create the analysis section to append
        analysis_section = f"\n\n---\n"
        analysis_section += f"# Análisis de IA\n"
        analysis_section += f"**Documento analizado:** {source_document_path}\n"
        analysis_section += f"**Fecha del Análisis:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        analysis_section += f"## Resumen\n{analysis}\n\n"
        analysis_section += f"---\n"

        # Append the analysis to the target document
        with open(target_document_path, 'a', encoding='utf-8') as file:
            file.write(analysis_section)

        # Verify the file was actually modified
        final_size = get_file_size(target_document_path)
        final_mod_time = get_file_mod_time(target_document_path)

        if final_size > initial_size and final_mod_time > initial_mod_time:
            print(f"Análisis del documento {source_document_path} agregado exitosamente a {target_document_path}")
            print(f"Tamaño antes: {initial_size} bytes, después: {final_size} bytes")
            return True
        else:
            print(f"Advertencia: El archivo {target_document_path} no parece haber sido modificado correctamente")
            return False

    except Exception as e:
        print(f"Error al agregar análisis a {target_document_path}: {str(e)}")
        return False


def validate_document_path(path):
    """Validate that the document path exists and is a file."""
    if not os.path.exists(path):
        print(f"Error: La ruta del documento no existe: {path}")
        return False

    if not os.path.isfile(path):
        print(f"Error: La ruta no es un archivo: {path}")
        return False

    return True


def load_documentation_paths(json_path):
    """Load documentation paths from the JSON file."""
    try:
        with open(json_path, 'r', encoding='utf-8') as file:
            data = json.load(file)

        if 'documentation_collection' not in data:
            print(f"Error: No se encontró la clave 'documentation_collection' en {json_path}")
            return []

        return data['documentation_collection']

    except FileNotFoundError:
        print(f"Error: Archivo JSON no encontrado: {json_path}")
        return []
    except json.JSONDecodeError:
        print(f"Error: JSON inválido en {json_path}")
        return []
    except Exception as e:
        print(f"Error cargando rutas de documentación: {str(e)}")
        return []


def main():
    parser = argparse.ArgumentParser(description="Analiza documentación con IA y agrega resultados")
    parser.add_argument(
        "document_path",
        nargs="?",
        help="Ruta a un documento específico para analizar (opcional)"
    )
    parser.add_argument(
        "--json-path",
        default=DEFAULT_JSON_PATH,
        help="Ruta al archivo JSON que contiene las rutas de documentación (predeterminado: documentation_paths.json)"
    )
    parser.add_argument(
        "--cli-tool",
        choices=["gemini", "qwen"],
        help="Herramienta CLI de IA para usar (gemini o qwen)"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Mostrar qué se analizaría sin ejecutar realmente la IA ni modificar archivos"
    )

    args = parser.parse_args()

    # Determine which AI CLI tool to use
    if args.cli_tool:
        cli_tool = args.cli_tool
    elif args.dry_run:
        # For dry-run, use a default tool to avoid prompting
        cli_tool = "gemini"
        print(f"[DRY RUN] Using default AI CLI tool: {cli_tool}")
    else:
        cli_tool = get_cli_choice()
    
    print(f"Usando herramienta CLI de IA: {cli_tool}")

    # Determine which documents to process
    if args.document_path:
        # Process a single document provided as command-line argument
        document_paths = [args.document_path]
        print(f"Procesando documento único: {args.document_path}")
    else:
        # Process all documents from the JSON file
        print(f"Cargando rutas de documentación desde: {args.json_path}")
        document_paths = load_documentation_paths(args.json_path)

        if not document_paths:
            print("No se cargaron rutas de documentación. Saliendo.")
            sys.exit(1)

        print(f"Se encontraron {len(document_paths)} archivos de documentación para procesar")

    # Target document to append all analyses to
    target_document = TARGET_DOCUMENT_PATH

    # Validate the target document exists
    if not validate_document_path(target_document):
        print(f"Error: Documento destino no encontrado: {target_document}")
        sys.exit(1)

    # Validate all document paths
    valid_documents = []
    for doc_path in document_paths:
        if doc_path == target_document:
            print(f"Saltando documento destino (no se analiza a sí mismo): {doc_path}")
            continue
        if validate_document_path(doc_path):
            valid_documents.append(doc_path)
        else:
            print(f"Saltando documento inválido: {doc_path}")

    if not valid_documents:
        print("No hay documentos válidos para procesar. Saliendo.")
        sys.exit(1)

    print(f"Procesando {len(valid_documents)} documentos válidos")

    # Target document to append all analyses to
    target_document = "/home/daniel/tron/programas/ProyectoPizza/CRONOLOGIA-EVOLUTIVA-DEL-PROYECTO.md"

    # Validate the target document exists
    if not validate_document_path(target_document):
        print(f"Error: Documento destino no encontrado: {target_document}")
        sys.exit(1)

    # Process each valid document
    processed_count = 0
    for i, doc_path in enumerate(valid_documents, 1):
        print(f"\n[{i}/{len(valid_documents)}] Procesando: {doc_path}")

        if args.dry_run:
            print(f"  [PRUEBA] Se analizaría {doc_path} y se agregaría a: {target_document}")
            continue

        # Run AI analysis on the document
        analysis = run_ai_analysis(cli_tool, doc_path)

        if analysis is None:
            print(f"  Fallo al obtener análisis para: {doc_path}")
            continue

        # Append the analysis to the target document
        success = append_analysis_to_document(target_document, doc_path, analysis)

        if success:
            processed_count += 1
            print(f"  Análisis de {doc_path} agregado exitosamente a {target_document}")
        else:
            print(f"  Fallo al agregar análisis de {doc_path} a {target_document}")

    print(f"\nProcesamiento completo. Se procesaron exitosamente {processed_count} de {len(valid_documents)} documentos.")
    print(f"Todos los análisis se agregaron al documento: {target_document}")

    if args.dry_run:
        print("\n[PRUEBA] No se modificaron archivos.")


if __name__ == "__main__":
    main()