import os
import lancedb
import kuzu
import yaml
import pandas as pd
import glob

# Configuración de visualización de Pandas
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 50)

def cargar_config():
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        config_path = os.path.join(base_dir, "config/config_optimo.yaml")
        with open(config_path, "r") as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        return {"database_config": {"root_path": "db_optimo"}}

def encontrar_rutas(root_path):
    databases_dir = os.path.join(root_path, "databases")
    
    if not os.path.exists(databases_dir):
        print(f"❌ No existe el directorio: {databases_dir}")
        return None, None, None

    # 1. Encontrar Usuario
    usuarios = [d for d in os.listdir(databases_dir) if os.path.isdir(os.path.join(databases_dir, d)) and d != "cognee_db"]
    if not usuarios:
        print("❌ No se encontraron carpetas de usuario (UUIDs).")
        return None, None, None
    
    user_id = usuarios[0]
    user_path = os.path.join(databases_dir, user_id)
    print(f"👤 Usuario detectado: {user_id}")

    # 2. Identificar Dataset ID basándonos en LanceDB
    dataset_id = None
    lance_path = None
    
    contenidos = os.listdir(user_path)
    for item in contenidos:
        if item.endswith(".lance.db"):
            lance_path = os.path.join(user_path, item)
            # El nombre del archivo es {DATASET_ID}.lance.db
            dataset_id = item.replace(".lance.db", "")
            break
    
    if not dataset_id:
        print("❌ No se pudo determinar el ID del dataset (falta .lance.db)")
        return None, None, None

    print(f"📦 Dataset ID detectado: {dataset_id}")

    # 3. Buscar Kuzu o Pickle
    kuzu_path = os.path.join(user_path, f"{dataset_id}.kuzu")
    pickle_path = os.path.join(user_path, f"{dataset_id}.pkl")

    tipo_grafo = "DESCONOCIDO"
    ruta_grafo = None

    if os.path.exists(kuzu_path):
        tipo_grafo = "KUZU"
        ruta_grafo = kuzu_path
    elif os.path.exists(pickle_path):
        tipo_grafo = "NETWORKX (PICKLE)"
        ruta_grafo = pickle_path
    
    return lance_path, ruta_grafo, tipo_grafo

def inspeccionar_vectores(db_path):
    print("\n" + "░"*60)
    print(f"🧬  INSPECCIÓN VECTORIAL (LanceDB)")
    print("░"*60)
    
    if not db_path:
        print("❌ No se detectó ruta para LanceDB.")
        return

    print(f"📂 Ruta: {os.path.basename(db_path)}")
    
    try:
        db = lancedb.connect(db_path)
        try:
            # Intenta listar tablas (soporte versiones nuevas/viejas)
            if hasattr(db, 'table_names'):
                tablas = db.table_names()
            else:
                tablas = list(db.keys())
        except:
            tablas = []

        if not isinstance(tablas, list):
            tablas = list(tablas)

        print(f"✅ Tablas encontradas: {len(tablas)}\n")
        
        for tabla_nombre in tablas:
            if not isinstance(tabla_nombre, str): continue

            print(f"   📄 Tabla: {tabla_nombre}")
            try:
                tbl = db.open_table(tabla_nombre)
                df = tbl.search().limit(1).to_pandas() # Limit 1 para no saturar
                
                if not df.empty:
                    if 'vector' in df.columns:
                        df['vec_dim'] = df['vector'].apply(lambda x: len(x) if x is not None else 0)
                        df = df.drop(columns=['vector'])
                    
                    # Formateo limpio
                    df_str = df.to_string(index=False, max_colwidth=60)
                    # Indentar para que se vea bonito
                    print('\n'.join(['      ' + line for line in df_str.split('\n')]))
                else:
                    print("      (Tabla vacía)")
            except Exception as e:
                print(f"      ↳ Error leyendo tabla: {e}")
            print("-" * 30)

    except Exception as e:
        print(f"❌ Error general en LanceDB: {e}")

def inspeccionar_grafo(ruta_grafo, tipo):
    print("\n" + "░"*60)
    print(f"🕸   INSPECCIÓN DE GRAFO ({tipo})")
    print("░"*60)
    
    if not ruta_grafo:
        print("❌ No se encontró ninguna base de datos de grafo.")
        return

    print(f"📂 Ruta: {ruta_grafo}")

    if tipo == "NETWORKX (PICKLE)":
        print("\n⚠️  AVISO: El grafo está almacenado como archivo Pickle (.pkl).")
        print("   Esto significa que Cognee usó NetworkX (en memoria) en lugar de Kuzu.")
        print("   Para usar Kuzu, debes configurar GRAPH_DATABASE_PROVIDER='kuzu' en la ingesta.")
        print("   (No se puede inspeccionar el .pkl con este visor de Kuzu).")
        return

    if tipo == "KUZU":
        try:
            db = kuzu.Database(ruta_grafo)
            conn = kuzu.Connection(db)
            
            nodos_comunes = ["Entity", "Document", "DocumentChunk", "TextSummary", "EntityType"]
            
            encontrado = False
            for nodo in nodos_comunes:
                try:
                    count_result = conn.execute(f"MATCH (n:{nodo}) RETURN count(n)").get_next()
                    count = count_result[0]
                    
                    if count > 0:
                        encontrado = True
                        print(f"\n🔵 Nodo: {nodo} (Total: {count})")
                        result = conn.execute(f"MATCH (n:{nodo}) RETURN n LIMIT 2")
                        while result.has_next():
                            row = result.get_next()
                            props = row[0] if row else {}
                            if isinstance(props, dict):
                                clean_props = {k: (v[:50] + "...") if isinstance(v, str) and len(v) > 50 else v for k, v in props.items()}
                                print(f"   ↳ {clean_props}")
                except RuntimeError:
                    pass

            if not encontrado:
                print("⚠️ Conexión exitosa a Kuzu, pero no se encontraron los nodos estándar.")
                try:
                    # Intento de listar cualquier tabla
                    print("   Listando tablas del sistema...")
                    conn.execute("CALL show_tables() RETURN *").get_as_df()
                except:
                    pass

        except Exception as e:
            print(f"❌ Error conectando a Kuzu: {e}")

def main():
    config = cargar_config()
    project_root = os.path.dirname(os.path.abspath(__file__))
    
    db_root_relative = config.get('database_config', {}).get('root_path', 'db_optimo')
    db_root = os.path.join(project_root, db_root_relative)
    
    print(f"🔍 Buscando bases de datos en: {db_root}")
    
    lance_path, graph_path, graph_type = encontrar_rutas(db_root)
    
    inspeccionar_vectores(lance_path)
    inspeccionar_grafo(graph_path, graph_type)

if __name__ == "__main__":
    main()
