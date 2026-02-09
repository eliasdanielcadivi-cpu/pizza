import os
import sys
import time
import psutil
import logging
import gc
from typing import List, Optional
import threading

# --- CONFIGURACIÓN DE "ACUSACIÓN" (LOGGING VERBOSO) ---
# Configuramos el nivel más alto para ver qué hace cada librería interna
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("reporte_memoria_acusador.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("CENTINELA_MEMORIA")

# Silenciar ligeramente librerías ruidosas que no son críticas para memoria
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)

# --- CONFIGURACIÓN AMBIENTAL FORZADA (Antes de importar Cognee) ---
# Esto asegura que Cognee use FastEmbed y no intente llamar a OpenAI
os.environ["EMBEDDING_PROVIDER"] = "fastembed"
# Usamos un modelo SOTA (State of the Art) soportado nativamente y muy eficiente
# BAAI/bge-small-en-v1.5 es increíblemente ligero y potente. 
# Si prefieres multilingüe pesado: "BAAI/bge-m3"
os.environ["EMBEDDING_MODEL"] = "BAAI/bge-small-en-v1.5" 
os.environ["EMBEDDING_DIMENSIONS"] = "384"
os.environ["COGNEE_LOG_LEVEL"] = "DEBUG"

# Importaciones diferidas para asegurar que el ENV se cargue primero
try:
    from fastembed import TextEmbedding
    from qdrant_client import QdrantClient
    from qdrant_client.models import Distance, VectorParams, PointStruct
except ImportError as e:
    logger.critical(f"Falta una librería crítica: {e}")
    sys.exit(1)

# --- CLASE CENTINELA DE MEMORIA ---
class CentinelaMemoria:
    """
    Vigila el consumo de RAM del proceso actual.
    Si supera el límite, pausa la ejecución o lanza una alerta.
    """
    def __init__(self, limite_mb: int = 2048, intervalo_check: float = 0.5):
        self.limite_mb = limite_mb
        self.intervalo = intervalo_check
        self.activo = True
        self.pausado = False
        self.proceso = psutil.Process(os.getpid())
        self.hilo = threading.Thread(target=self._vigilar, daemon=True)
        self.max_uso = 0

    def iniciar(self):
        logger.info(f"🛡️ Centinela iniciado. Límite: {self.limite_mb} MB")
        self.hilo.start()

    def _vigilar(self):
        while self.activo:
            memoria_info = self.proceso.memory_info()
            rss_mb = memoria_info.rss / 1024 / 1024  # Resident Set Size en MB
            
            if rss_mb > self.max_uso:
                self.max_uso = rss_mb

            if rss_mb > self.limite_mb:
                logger.warning(f"⚠️ ALERTA DE MEMORIA: Uso actual {rss_mb:.2f} MB excede límite {self.limite_mb} MB")
                self.pausado = True
                # Aquí podríamos lanzar una excepción o forzar GC
                gc.collect()
            else:
                if self.pausado and rss_mb < (self.limite_mb * 0.8):
                    logger.info("✅ Memoria estabilizada. Reanudando operaciones.")
                    self.pausado = False
            
            time.sleep(self.intervalo)

    def detener(self):
        self.activo = False
        logger.info(f"🛑 Centinela detenido. Pico máximo de RAM: {self.max_uso:.2f} MB")

# --- LÓGICA DE PRUEBA ---

def probar_carga_modelo():
    logger.info("--- FASE 1: Carga del Modelo (Bare Metal) ---")
    try:
        logger.debug(f"Iniciando FastEmbed con modelo: {os.environ['EMBEDDING_MODEL']}")
        # FastEmbed descarga y carga el modelo ONNX cuantizado en RAM aquí
        modelo = TextEmbedding(model_name=os.environ['EMBEDDING_MODEL'])
        logger.info("✅ Modelo cargado exitosamente en memoria.")
        return modelo
    except Exception as e:
        logger.error(f"❌ Fallo crítico cargando modelo: {e}", exc_info=True)
        raise

def probar_vectorizacion_y_guardado(modelo, cliente_qdrant, nombre_coleccion, num_documentos=100):
    logger.info(f"--- FASE 2: Vectorización y Guardado ({num_documentos} docs) ---")
    
    # Generar datos sintéticos para la prueba
    textos = [f"Este es el documento de prueba número {i} para validar la memoria cognitiva del sistema pizza." for i in range(num_documentos)]
    
    logger.debug("Iniciando generación de embeddings (Batch processing)...")
    start_time = time.time()
    
    # FastEmbed es un generador, es muy eficiente en memoria
    embeddings_generator = modelo.embed(textos)
    
    puntos = []
    idx = 0
    
    # Consumimos el generador
    for vector in embeddings_generator:
        puntos.append(PointStruct(id=idx, vector=vector.tolist(), payload={"texto": textos[idx]}))
        idx += 1
        
        # Guardado por lotes pequeños para no saturar RAM
        if len(puntos) >= 50:
            logger.debug(f"Subiendo lote de 50 vectores a Qdrant...")
            cliente_qdrant.upsert(
                collection_name=nombre_coleccion,
                points=puntos
            )
            puntos = [] # Liberar memoria de la lista
            gc.collect() # Sugerencia al recolector de basura

    # Subir remanentes
    if puntos:
        cliente_qdrant.upsert(collection_name=nombre_coleccion, points=puntos)

    end_time = time.time()
    logger.info(f"✅ Procesamiento completado en {end_time - start_time:.2f} segundos.")

def main():
    # 1. Iniciar Centinela (Límite estricto de 1GB para probar eficiencia)
    centinela = CentinelaMemoria(limite_mb=1024)
    centinela.iniciar()

    cliente_qdrant = None
    nombre_coleccion = "test_memoria_fastembed"

    try:
        # 2. Conexión a Qdrant
        logger.info("Conectando a Qdrant...")
        cliente_qdrant = QdrantClient(url="http://localhost:6333")
        
        # Recrear colección para prueba limpia
        if cliente_qdrant.collection_exists(nombre_coleccion):
            cliente_qdrant.delete_collection(nombre_coleccion)
        
        cliente_qdrant.create_collection(
            collection_name=nombre_coleccion,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE),
        )
        logger.info("Colección Qdrant lista.")

        # 3. Cargar Modelo
        modelo = probar_carga_modelo()

        # 4. Ejecutar carga de trabajo
        # Aumenta este número para estresar más la memoria
        probar_vectorizacion_y_guardado(modelo, cliente_qdrant, nombre_coleccion, num_documentos=1000)

# 5. Prueba de Lectura/Búsqueda
        logger.info("--- FASE 3: Prueba de Recuperación ---")
        query = "memoria cognitiva pizza"
        logger.debug(f"Vectorizando query: '{query}'")
        query_vector = list(modelo.embed([query]))[0]
        
        # CORRECCIÓN: Usamos query_points que es el método nativo de bajo nivel
        # y funciona en todas las versiones recientes.
        respuesta = cliente_qdrant.query_points(
            collection_name=nombre_coleccion,
            query=query_vector,
            limit=3
        )
        
        resultados = respuesta.points
        
        logger.info(f"Resultados encontrados: {len(resultados)}")
        for res in resultados:
            # Nota: payload puede venir como objeto o dict dependiendo de la versión
            logger.info(f"Score: {res.score:.4f} | Payload: {res.payload}")

    except Exception as e:
        logger.critical(f"❌ La prueba falló: {e}", exc_info=True)
    finally:
        centinela.detener()
        logger.info("Script finalizado.")

if __name__ == "__main__":
    main()
