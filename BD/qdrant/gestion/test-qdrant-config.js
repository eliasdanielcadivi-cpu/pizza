/**
 * test-qdrant-config.js
 * 
 * Script para probar la configuración de Qdrant
 */

import { QdrantClient } from '@qdrant/js-client-rest';

const client = new QdrantClient({
  url: process.env.QDRANT_URL || 'http://localhost:6333',
});

const COLLECTION_NAME = 'test_config_validation';

async function testQdrantConfig() {
  try {
    console.log('🔍 Probando configuración de Qdrant...');
    
    // Eliminar colección si existe
    try {
      await client.deleteCollection(COLLECTION_NAME);
      console.log(`🗑️ Colección ${COLLECTION_NAME} eliminada (si existía)`);
    } catch (error) {
      console.log(`⚠️ Colección ${COLLECTION_NAME} no existía previamente`);
    }

    console.log('📦 Creando colección con cuantización escalar...');
    
    // Intentar crear colección con la configuración exacta
    await client.createCollection(COLLECTION_NAME, {
      vectors: {
        size: 1536,
        distance: 'Cosine',
      },
      optimizers_config: {
        memmap_threshold: 20000,
        indexing_threshold: 20000,
      },
      on_disk_payload: true,
      quantization_config: { 
        scalar: { 
          type: 'int8',
          quantile: 0.99,
          always_ram: true 
        } 
      }
    });

    console.log('✅ Colección creada exitosamente con cuantización escalar');

    // Obtener información de la colección para verificar la configuración
    const collectionInfo = await client.getCollection(COLLECTION_NAME);
    console.log('📋 Información de la colección:');
    console.log(JSON.stringify(collectionInfo, null, 2));

    // Verificar específicamente la configuración de cuantización
    if (collectionInfo.config && collectionInfo.config.quantization_config) {
      console.log('🔍 Configuración de cuantización encontrada:');
      console.log('- Tipo:', collectionInfo.config.quantization_config.scalar?.type);
      console.log('- Cuantil:', collectionInfo.config.quantization_config.scalar?.quantile);
    } else {
      console.log('⚠️ No se encontró configuración de cuantización en la respuesta');
    }

    // Insertar un punto de prueba
    console.log('📥 Insertando punto de prueba...');
    const testVector = Array.from({ length: 1536 }, () => Math.random());
    
    await client.upsert(COLLECTION_NAME, {
      wait_result: true,
      points: [{
        id: 1,
        vector: testVector,
        payload: { test: 'data', value: 123 }
      }]
    });

    console.log('✅ Punto insertado exitosamente');

    // Realizar una búsqueda
    console.log('🔍 Realizando búsqueda de prueba...');
    const searchResult = await client.search(COLLECTION_NAME, {
      vector: testVector,
      limit: 1,
      with_payload: true
    });

    console.log('📊 Resultados de búsqueda:', searchResult.length);
    if (searchResult.length > 0) {
      console.log('- Score:', searchResult[0].score);
      console.log('- Payload:', searchResult[0].payload);
    }

    // Limpiar: eliminar la colección de prueba
    await client.deleteCollection(COLLECTION_NAME);
    console.log(`🧹 Colección ${COLLECTION_NAME} eliminada después de las pruebas`);

    console.log('🎉 Prueba de configuración de Qdrant completada exitosamente');
  } catch (error) {
    console.error('💥 Error durante la prueba de configuración:', error.message);
    console.error('Stack:', error.stack);
    
    // Registrar error en archivo de log
    const fs = await import('fs');
    const logMessage = `[${new Date().toISOString()}] ERROR: ${error.message}\n${error.stack}\n\n`;
    fs.writeFileSync('./logs/dev/FAILURE_VALIDATION.log', logMessage, { flag: 'a' });
    console.log('📁 Error registrado en ./logs/dev/FAILURE_VALIDATION.log');
    
    process.exit(1);
  }
}

testQdrantConfig();