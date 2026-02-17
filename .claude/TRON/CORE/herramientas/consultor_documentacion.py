#!/usr/bin/env python3
"""
EL CONSULTOR: Herramienta para consultar la documentación oficial de Claude Code.
Envuelve el script ~/.claude-code-docs/claude-docs-helper.sh para proporcionar
acceso a la documentación local instalada de Claude Code.
"""

import subprocess
import sys
import os

def consultar_documentacion(tema=None):
    """
    Consulta la documentación de Claude Code usando el helper local.

    Args:
        tema (str, optional): Tema específico a consultar. Si es None, lista todos los temas.

    Returns:
        str: Salida del comando /docs con la documentación solicitada.
    """
    helper_path = os.path.expanduser("~/.claude-code-docs/claude-docs-helper.sh")

    if not os.path.exists(helper_path):
        return "❌ ERROR: No se encontró el helper de documentación de Claude Code.\n" \
               "Instala Claude Code Docs con: curl -fsSL https://raw.githubusercontent.com/ericbuess/claude-code-docs/main/install.sh | bash"

    try:
        if tema:
            # Ejecutar /docs <tema>
            cmd = [helper_path, tema]
        else:
            # Ejecutar /docs sin argumentos para listar temas
            cmd = [helper_path]

        resultado = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return resultado.stdout
    except subprocess.CalledProcessError as e:
        return f"❌ Error al ejecutar el helper de documentación:\n{e.stderr}"
    except Exception as e:
        return f"❌ Error inesperado: {str(e)}"

def mostrar_ayuda():
    """Muestra la ayuda de uso de esta herramienta."""
    ayuda = """
EL CONSULTOR - Documentación de Claude Code
===========================================

Uso:
  python3 consultor_documentacion.py [tema]

Argumentos:
  tema (opcional): Tema específico a consultar. Si no se proporciona, se listan todos los temas disponibles.

Ejemplos:
  python3 consultor_documentacion.py                     # Listar todos los temas
  python3 consultor_documentacion.py skills              # Consultar documentación sobre skills
  python3 consultor_documentacion.py hooks               # Consultar documentación sobre hooks
  python3 consultor_documentacion.py slash-commands      # Consultar documentación sobre slash commands

Temas comunes:
  skills, hooks, slash-commands, mcp, configuration, memory, sub-agents, plugins

Esta herramienta utiliza la documentación local instalada por Claude Code Docs.
"""
    return ayuda

def main():
    """Función principal para ejecución directa."""
    if len(sys.argv) > 1 and sys.argv[1] in ["--help", "-h", "help"]:
        print(mostrar_ayuda())
        sys.exit(0)

    tema = None
    if len(sys.argv) > 1:
        tema = sys.argv[1]

    resultado = consultar_documentacion(tema)
    print(resultado)

if __name__ == "__main__":
    main()