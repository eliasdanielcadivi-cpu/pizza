import os
import sys
import time
import psutil
import logging
import gc
import shutil
import threading

# --- CONFIGURACIÓN DE "ACUSACIÓN" (LOGGING VERBOSO) ---
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("CENTINELA_MULTILINGUE")

# Silenciar librerías ruidosas para ver solo lo importante
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("urllib3").setLevel(logging.WARNING)

# --- CONFIGURACIÓN AMBIENTAL FORZADA ---
# Definimos el proveedor como FastEmbed (Bare Metal)
os.environ["EMBEDDING_PROVIDER"] = "fastembed"

# --- SELECCIÓN DEL MODELO MULTILINGÜE ---
# Usamos 'paraphrase-multilingual-MiniLM-L12-v2'.
# Es un modelo "Teacher-Student" entrenado en 50+ idiomas.
# Dimensiones: 384 | Tamaño en RAM: ~200MB | Velocidad: Extrema
os.environ["EMBEDDING_MODEL"] = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
os.environ["EMBEDDING_DIMENSIONS"] = "384"
os.environ["COGNEE_LOG_LEVEL"] = "DEBUG"

# Importaciones diferidas con manejo de errores
try:
    from fastembed import TextEmbedding
    from qdrant_client import QdrantClient
    from qdrant_client.models import Distance, VectorParams, PointStruct
except ImportError as e:
    logger.critical(f"❌ Falta librería crítica: {e}")
    sys.exit(1)

# --- CLASE CENTINELA DE MEMORIA ---
class CentinelaMemoria:
    """Vigila que el proceso no consuma más RAM de la permitida."""
    def __init__(self, limite_mb: int = 1500, intervalo_check: float = 0.5):
        self.limite_mb = limite_mb
        self.intervalo = intervalo_check
        self.activo = True
        self.pausado = False
        self.proceso = psutil.Process(os.getpid())
        self.hilo = threading.Thread(target=self._vigilar, daemon=True)
        self.max_uso = 0

    def iniciar(self):
        logger.info(f"🛡️ Centinela Multilingüe iniciado. Límite RAM: {self.limite_mb} MB")
        self.hilo.start()

    def _vigilar(self):
        while self.activo:
            try:
                memoria_info = self.proceso.memory_info()
                rss_mb = memoria_info.rss / 1024 / 1024
                
                if rss_mb > self.max_uso:
                    self.max_uso = rss_mb

                if rss_mb > self.limite_mb:
                    logger.warning(f"⚠️ ALERTA MEMORIA: {rss_mb:.2f} MB > {self.limite_mb} MB")
                    self.pausado = True
                    gc.collect() # Forzar limpieza
                else:
                    if self.pausado and rss_mb < (self.limite_mb * 0.8):
                        logger.info("✅ Memoria estabilizada. Reanudando.")
                        self.pausado = False
            except Exception:
                pass # Evitar que el centinela rompa el script principal
            
            time.sleep(self.intervalo)

    def detener(self):
        self.activo = False
        logger.info(f"🛑 Centinela detenido. Pico RAM: {self.max_uso:.2f} MB")

# --- LÓGICA DE PRUEBA ---
def probar_carga_modelo():
    logger.info("--- FASE 1: Carga del Modelo Multilingüe (ONNX) ---")
    try:
        logger.debug(f"Solicitando a FastEmbed: {os.environ['EMBEDDING_MODEL']}")
        # Esto descargará automáticamente los binarios ONNX optimizados
        modelo = TextEmbedding(model_name=os.environ['EMBEDDING_MODEL'])
        logger.info("✅ Modelo cargado en RAM exitosamente.")
        return modelo
    except Exception as e:
        logger.error(f"❌ Fallo cargando modelo: {e}")
        raise

def probar_flujo_espanol(modelo, cliente_qdrant, nombre_coleccion, num_docs=500):
    logger.info(f"--- FASE 2: Estrés en Español ({num_docs} documentos) ---")
    
    # Generamos datos en ESPAÑOL para probar la capacidad multilingüe
    textos = [
        f"Documento {i}: La pizza napolitana requiere una masa fermentada por 24 horas." if i % 2 == 0 
        else f"Documento {i}: El sistema cognitivo debe recordar las preferencias del usuario." 
        for i in range(num_docs)
    ]
    
    start_time = time.time()
    logger.debug("Iniciando vectorización masiva...")
    
    # Generador perezoso (Lazy) para ahorro de memoria
    embeddings_generator = modelo.embed(textos)
    
    puntos = []
    idx = 0
    
    for vector in embeddings_generator:
        # Creamos el punto con payload en español
        puntos.append(PointStruct(
            id=idx, 
            vector=vector.tolist(), 
            payload={"contenido": textos[idx], "idioma": "es"}
        ))
        idx += 1
        
        # Inserción por lotes (Batching)
        if len(puntos) >= 50:
            cliente_qdrant.upsert(collection_name=nombre_coleccion, points=puntos)
            puntos = []
            if idx % 100 == 0:
                sys.stdout.write(f"[{idx}]")
                sys.stdout.flush()

    # Subir el resto
    if puntos:
        cliente_qdrant.upsert(collection_name=nombre_coleccion, points=puntos)

    logger.info(f"\n✅ Procesamiento completado: {time.time() - start_time:.2f}s")

def main():
    # Límite de 1.5GB para dar margen a la carga inicial del modelo
    centinela = CentinelaMemoria(limite_mb=1500) 
    centinela.iniciar()

    nombre_coleccion = "memoria_pizza_multilingue"

    try:
        logger.info("Conectando a Qdrant Local...")
        cliente_qdrant = QdrantClient(url="http://localhost:6333")
        
        # Limpieza inicial
        if cliente_qdrant.collection_exists(nombre_coleccion):
            cliente_qdrant.delete_collection(nombre_coleccion)
        
        # Crear colección con dimensiones correctas (384 para MiniLM)
        cliente_qdrant.create_collection(
            collection_name=nombre_coleccion,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE),
        )

        # Cargar y Ejecutar
        modelo = probar_carga_modelo()
        probar_flujo_espanol(modelo, cliente_qdrant, nombre_coleccion)

        # --- FASE 3: PRUEBA DE RECUPERACIÓN SEMÁNTICA ---
        logger.info("--- FASE 3: Búsqueda Semántica en Español ---")
        
        # Consulta en español que no coincide palabra por palabra, pero sí en significado
        query = "tiempo de fermentación de la masa"
        logger.debug(f"Pregunta: '{query}'")
        
        # Vectorizar pregunta
        query_vector = list(modelo.embed([query]))[0]
        
        # Búsqueda usando el método corregido query_points
        respuesta = cliente_qdrant.query_points(
            collection_name=nombre_coleccion,
            query=query_vector,
            limit=2
        )
        
        logger.info(f"Resultados para: '{query}'")
        for res in respuesta.points:
            logger.info(f"🎯 Score: {res.score:.4f} | Texto: {res.payload['contenido']}")

    except Exception as e:
        logger.critical(f"❌ Error fatal en la prueba: {e}", exc_info=True)
    finally:
        centinela.detener()
        logger.info("Prueba finalizada.")

if __name__ == "__main__":
    main()
