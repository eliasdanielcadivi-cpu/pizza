#!/usr/bin/env python3
"""
Script de diagnóstico para verificar las rutas de la base de datos
"""
import os
import yaml
import sys

# --- 1. GESTIÓN DE RUTAS ---
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(script_dir, '..'))

if project_root not in sys.path:
    sys.path.append(project_root)

def diagnosticar_rutas():
    print("🔍 DIAGNÓSTICO DE RUTAS DEL PROYECTO")
    print("="*50)
    print(f"Directorio del script: {script_dir}")
    print(f"Raíz del proyecto: {project_root}")
    
    # Leer configuración
    config_path = os.path.join(project_root, "config", "config_lab.yaml")
    print(f"\n Leyendo configuración desde: {config_path}")
    
    try:
        with open(config_path, "r") as f:
            config = yaml.safe_load(f)
        print("✅ Configuración leída correctamente")
    except FileNotFoundError:
        print(f"❌ No se encontró el archivo de configuración en: {config_path}")
        return
    
    # Mostrar configuración de base de datos
    dc = config['database_config']
    print(f"\nConfiguración de base de datos:")
    print(f"  graph_provider: {dc['graph_provider']}")
    print(f"  vector_provider: {dc['vector_provider']}")
    print(f"  root_path: {dc['root_path']}")
    print(f"  vector_db_path: {dc['vector_db_path']}")
    
    # Calcular rutas absolutas
    db_root_abs = os.path.join(project_root, dc['root_path'])
    vector_db_abs = os.path.join(project_root, dc['vector_db_path'])
    
    print(f"\nRutas calculadas:")
    print(f"  SYSTEM_ROOT_DIRECTORY: {db_root_abs}")
    print(f"  VECTOR_DB_URL: {vector_db_abs}")
    
    # Verificar existencia de directorios
    print(f"\nVerificación de directorios:")
    print(f"  Directorio raíz existe: {os.path.exists(db_root_abs)}")
    print(f"  Directorio vector DB existe: {os.path.exists(vector_db_abs)}")
    
    if os.path.exists(db_root_abs):
        print(f"  Contenido de {db_root_abs}:")
        for item in os.listdir(db_root_abs):
            print(f"    - {item}")
    
    if os.path.exists(vector_db_abs):
        print(f"  Contenido de {vector_db_abs}:")
        for item in os.listdir(vector_db_abs):
            print(f"    - {item}")
    
    # Mostrar variables de entorno que se van a establecer
    print(f"\nVariables de entorno que se establecerán:")
    print(f"  GRAPH_DATABASE_PROVIDER: {dc['graph_provider']}")
    print(f"  VECTOR_DB_PROVIDER: {dc['vector_provider']}")
    print(f"  SYSTEM_ROOT_DIRECTORY: {db_root_abs}")
    print(f"  VECTOR_DB_URL: {vector_db_abs}")

if __name__ == "__main__":
    diagnosticar_rutas()