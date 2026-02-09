import os
import sys
import lancedb
import kuzu
import yaml
import pandas as pd

# Configuración de visualización de Pandas
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 50)

def cargar_config():
    with open("config/config_optimo.yaml", "r") as f:
        return yaml.safe_load(f)

def inspeccionar_vectores(db_path):
    print("\n" + "="*50)
    print(f"🧬 INSPECCIÓN VECTORIAL (LanceDB): {db_path}")
    print("="*50)
    
    try:
        db = lancedb.connect(db_path)
        tablas = db.table_names()
        print(f"📂 Tablas encontradas: {tablas}")
        
        for tabla_nombre in tablas:
            print(f"\n--- Tabla: {tabla_nombre} ---")
            tbl = db.open_table(tabla_nombre)
            # Convertir a Pandas para visualización legible
            df = tbl.search().limit(5).to_pandas()
            
            if not df.empty:
                # Ocultar el vector raw para no llenar la pantalla, mostrar dimensiones
                if 'vector' in df.columns:
                    df['vector_dims'] = df['vector'].apply(lambda x: len(x) if x is not None else 0)
                    df = df.drop(columns=['vector'])
                print(df)
            else:
                print("(Tabla vacía)")
    except Exception as e:
        print(f"❌ Error leyendo LanceDB: {e}")

def inspeccionar_grafo(root_path):
    print("\n" + "="*50)
    print(f"🕸️ INSPECCIÓN DE GRAFO (KuzuDB): {root_path}")
    print("="*50)
    
    # La ruta de Kuzu suele estar dentro de 'databases' y luego un UUID o nombre
    # Buscamos recursivamente la carpeta que contiene 'database.kuzu' o estructura similar
    db_path = None
    databases_dir = os.path.join(root_path, "databases")
    
    if os.path.exists(databases_dir):
        for item in os.listdir(databases_dir):
            # Asumimos que la carpeta dentro de databases es la DB
            posible_path = os.path.join(databases_dir, item)
            if os.path.isdir(posible_path):
                db_path = posible_path
                break
    
    if not db_path:
        print(f"❌ No se encontró base de datos Kuzu en {databases_dir}")
        return

    print(f"📂 Conectando a Kuzu en: {db_path}")
    
    try:
        db = kuzu.Database(db_path)
        conn = kuzu.Connection(db)
        
        # 1. Listar Tablas de Nodos
        print("\n--- Nodos (Entidades) ---")
        # Kuzu no tiene un comando simple 'SHOW TABLES' universal, intentamos listar nodos conocidos
        # Cognee suele crear nodos como 'Entity', 'Document', 'Chunk'
        
        nodos_comunes = ["Entity", "Document", "DocumentChunk", "TextSummary"]
        for nodo in nodos_comunes:
            try:
                result = conn.execute(f"MATCH (n:{nodo}) RETURN n LIMIT 3")
                while result.has_next():
                    print(f"[{nodo}]: {result.get_next()}")
            except Exception:
                pass # La tabla puede no existir

        # 2. Listar Relaciones
        print("\n--- Relaciones (Aristas) ---")
        try:
            # Consulta genérica de relaciones
            result = conn.execute("MATCH (a)-[r]->(b) RETURN label(a), label(r), label(b) LIMIT 5")
            while result.has_next():
                print(f"Relación: {result.get_next()}")
        except Exception as e:
            print(f"Error consultando relaciones: {e}")

    except Exception as e:
        print(f"❌ Error leyendo Kuzu: {e}")

def main():
    config = cargar_config()
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    
    # Rutas absolutas
    vector_path = os.path.join(project_root, config['database_config']['vector_db_path'])
    graph_root = os.path.join(project_root, config['database_config']['root_path'])
    
    inspeccionar_vectores(vector_path)
    inspeccionar_grafo(graph_root)

if __name__ == "__main__":
    main()
