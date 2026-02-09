/**
 * test-qdrant-primitives.js
 * 
 * QD_COLL_CREATE: Crear una colección llamada test_knowledge optimizada para 8GB (on_disk: true).
 * QD_POINT_UPSERT: Insertar un punto con un vector de prueba y un payload que incluya un pb_id ficticio.
 * QD_SEARCH_PERSPICACIOUS: Realizar una búsqueda y validar que el score sea mayor a 0 y que el payload devuelto no sea null.
 */

import { QdrantClient } from '@qdrant/js-client-rest';

// Configurar cliente de Qdrant
const client = new QdrantClient({
  url: process.env.QDRANT_URL || 'http://localhost:6333',
});

// Constantes para las operaciones
const COLLECTION_NAME = 'test_knowledge';

async function main() {
  try {
    console.log('🔍 Iniciando pruebas de primitivas de Qdrant...');

    // QD_COLL_CREATE: Crear colección optimizada para 8GB con on_disk: true
    console.log(`📦 Creando colección: ${COLLECTION_NAME}`);
    
    // Eliminar colección si ya existe
    try {
      await client.deleteCollection(COLLECTION_NAME);
      console.log(`🗑️ Colección ${COLLECTION_NAME} eliminada (si existía)`);
    } catch (error) {
      // Si no existe, no hay problema
      console.log(`⚠️ Colección ${COLLECTION_NAME} no existía previamente`);
    }

    // Crear colección con configuración específica
    await client.createCollection(COLLECTION_NAME, {
      vectors: {
        size: 1536, // Tamaño típico para embeddings OpenAI
        distance: 'Cosine',
      },
      optimizers_config: {
        memmap_threshold: 20000, // Umbral para usar memoria mapeada a disco
        indexing_threshold: 20000, // Umbral para indexar en disco
      },
      on_disk_payload: true, // Almacenar payload en disco para optimizar RAM
      quantization_config: { 
        scalar: { 
          type: 'int8',
          quantile: 0.99,
          always_ram: true 
        } 
      } // Configuración para ahorrar RAM
    });

    console.log(`✅ Colección ${COLLECTION_NAME} creada exitosamente con optimizaciones`);

    // QD_POINT_UPSERT: Insertar un punto con vector de prueba y payload con pb_id ficticio
    console.log('📥 Insertando punto de prueba...');
    
    // Generar vector de prueba (1536 dimensiones simuladas)
    const testVector = Array.from({ length: 1536 }, () => Math.random());
    
    const points = [{
      id: 1,
      vector: testVector,
      payload: {
        pb_id: 'pb_fake_test_id_12345',
        title: 'Documento de prueba para sincronización',
        content: 'Este es un contenido de ejemplo para probar la integración entre PocketBase y Qdrant',
        timestamp: new Date().toISOString(),
        metadata: {
          source: 'test',
          type: 'knowledge',
          tags: ['test', 'integration', 'qdrant', 'pocketbase']
        }
      }
    }];

    await client.upsert(COLLECTION_NAME, {
      wait_result: true,
      points,
    });

    console.log('✅ Punto insertado exitosamente');

    // QD_SEARCH_PERSPICACIOUS: Realizar búsqueda y validar resultados
    console.log('🔍 Realizando búsqueda perspicaz...');
    
    // Buscar usando el mismo vector de prueba
    const searchResult = await client.search(COLLECTION_NAME, {
      vector: testVector,
      limit: 5,
      with_payload: true,
    });

    console.log(`📊 Resultados encontrados: ${searchResult.length}`);

    // Validar resultados
    let validationPassed = true;
    
    if (searchResult.length === 0) {
      console.error('❌ ERROR: No se encontraron resultados de búsqueda');
      validationPassed = false;
    } else {
      for (const result of searchResult) {
        if (result.score <= 0) {
          console.error(`❌ ERROR: Score inválido encontrado: ${result.score}`);
          validationPassed = false;
        }
        
        if (!result.payload) {
          console.error('❌ ERROR: Payload nulo encontrado en resultado');
          validationPassed = false;
        }
        
        if (result.payload && result.payload.pb_id !== 'pb_fake_test_id_12345') {
          console.error(`❌ ERROR: pb_id no coincide. Esperado: pb_fake_test_id_12345, Obtenido: ${result.payload.pb_id}`);
          validationPassed = false;
        }
        
        console.log(`✅ Resultado válido - Score: ${result.score}, pb_id: ${result.payload?.pb_id}`);
      }
    }

    if (validationPassed) {
      console.log('🎉 ¡Todas las validaciones pasaron exitosamente!');
      console.log('✨ Pruebas de primitivas de Qdrant completadas correctamente');
    } else {
      console.error('💥 Algunas validaciones fallaron');
      process.exit(1);
    }

  } catch (error) {
    console.error('💥 Error durante las pruebas:', error.message);
    process.exit(1);
  } finally {
    // Limpiar: eliminar la colección de prueba
    try {
      await client.deleteCollection(COLLECTION_NAME);
      console.log(`🧹 Colección ${COLLECTION_NAME} eliminada después de las pruebas`);
    } catch (cleanupError) {
      console.warn(`⚠️ Advertencia al limpiar: ${cleanupError.message}`);
    }
  }
}

// Ejecutar función principal
main();