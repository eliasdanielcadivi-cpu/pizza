/**
 * debug-qdrant-id-issue.js
 * 
 * Script para depurar el problema con los IDs en Qdrant
 */

import { QdrantClient } from '@qdrant/js-client-rest';

const client = new QdrantClient({
  url: process.env.QDRANT_URL || 'http://localhost:6333',
});

const COLLECTION_NAME = 'debug_id_test';

async function debugIdIssue() {
  try {
    console.log('🔍 Depurando problema con IDs en Qdrant...');

    // Eliminar colección si existe
    try {
      await client.deleteCollection(COLLECTION_NAME);
      console.log(`🗑️ Colección ${COLLECTION_NAME} eliminada (si existía)`);
    } catch (error) {
      console.log(`⚠️ Colección ${COLLECTION_NAME} no existía previamente`);
    }

    // Crear colección
    await client.createCollection(COLLECTION_NAME, {
      vectors: {
        size: 4, // Vector pequeño para pruebas
        distance: 'Cosine',
      },
      on_disk_payload: true
    });

    console.log('✅ Colección creada');

    // Probar diferentes tipos de IDs
    const testIds = [
      { id: 1, type: 'number' },
      { id: 'test_id_123', type: 'string-alphanumeric' },
      { id: 'xy8wdhklos2zmnc', type: 'pb-like-string' }, // Similar al ID de PocketBase
      { id: 'test-id-with-hyphens', type: 'string-with-hyphens' },
      { id: 'test.id.with.dots', type: 'string-with-dots' }
    ];

    for (const testId of testIds) {
      try {
        console.log(`\n📝 Probando inserción con ID tipo ${testId.type}: ${testId.id}`);
        
        const testVector = [0.1, 0.2, 0.3, 0.4];
        
        await client.upsert(COLLECTION_NAME, {
          wait_result: true,
          points: [{
            id: testId.id,
            vector: testVector,
            payload: { test_type: testId.type, original_id: testId.id }
          }]
        });

        console.log(`✅ Éxito con ID tipo ${testId.type}`);
      } catch (insertError) {
        console.log(`❌ Fallo con ID tipo ${testId.type}: ${insertError.message}`);
      }
    }

    // Limpiar: eliminar la colección de prueba
    await client.deleteCollection(COLLECTION_NAME);
    console.log(`🧹 Colección ${COLLECTION_NAME} eliminada después de las pruebas`);

    console.log('🎉 Prueba de IDs en Qdrant completada');
  } catch (error) {
    console.error('💥 Error durante la depuración:', error.message);
    console.error('Stack:', error.stack);
    process.exit(1);
  }
}

debugIdIssue();