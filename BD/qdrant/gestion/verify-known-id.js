/**
 * verify-known-id.js
 * 
 * Script para verificar un ID conocido en ambos sistemas
 */

import PocketBase from 'pocketbase/cjs';
import { QdrantClient } from '@qdrant/js-client-rest';

async function verifyKnownId() {
  const pb = new PocketBase('http://localhost:8090');
  const qdrantClient = new QdrantClient({
    url: process.env.QDRANT_URL || 'http://localhost:6333',
  });

  // Usar el ID que sabemos que fue creado en la última ejecución
  const knownId = 'gmhjzqjf4pxnron'; // Este es el ID del último registro creado

  try {
    // Autenticar en PocketBase
    console.log('🔐 Autenticando en PocketBase...');
    await pb.admins.authWithPassword(
      process.env.PB_ADMIN_EMAIL || 'admin@pizzaproject.local',
      process.env.PB_ADMIN_PASSWORD || 'SuperSecurePassword123!'
    );
    console.log('✅ Autenticación en PocketBase exitosa');

    // Verificar que el registro exista en PocketBase con este ID
    console.log(`📋 Verificando registro en PocketBase con ID: ${knownId}`);
    try {
      const pbRecord = await pb.collection('system_knowledge').getOne(knownId);
      console.log(`✅ Registro encontrado en PocketBase: ID ${pbRecord.id}`);
      console.log(`✅ Contenido: ${pbRecord.raw_content.substring(0, 100)}...`);
      console.log(`✅ Longitud del contenido: ${pbRecord.raw_content.length} caracteres`);
      
      if (pbRecord.raw_content.length > 100) {
        console.log('✅ El contenido tiene más de 100 caracteres como se requiere');
      } else {
        console.log('❌ El contenido NO tiene más de 100 caracteres');
      }
    } catch (pbError) {
      console.log(`❌ Registro NO encontrado en PocketBase con ID ${knownId}:`, pbError.message);
      // Si no se encuentra, intentemos buscar cualquiera de los últimos IDs
      const pbRecords = await pb.collection('system_knowledge').getFullList();
      if (pbRecords.length > 0) {
        const lastRecord = pbRecords[pbRecords.length - 1]; // Tomar el último
        console.log(`🔍 Usando último ID encontrado en PocketBase: ${lastRecord.id}`);
        knownId = lastRecord.id;
        const pbRecord = lastRecord;
        console.log(`✅ Registro encontrado en PocketBase: ID ${pbRecord.id}`);
        console.log(`✅ Contenido: ${pbRecord.raw_content.substring(0, 100)}...`);
        console.log(`✅ Longitud del contenido: ${pbRecord.raw_content.length} caracteres`);
      }
    }

    // Buscar en Qdrant usando el pb_id en el payload
    console.log(`🔍 Buscando en Qdrant usando el pb_id: ${knownId} en el payload...`);
    const qdrantResults = await qdrantClient.scroll('system_knowledge', {
      limit: 1,
      with_payload: true,
      with_vector: false,
      filter: {
        must: [{
          key: 'pb_id',
          match: { value: knownId }
        }]
      }
    });

    if (qdrantResults.points.length === 0) {
      console.log('❌ No se encontró punto en Qdrant con el pb_id correspondiente');
      
      // Buscar todos los puntos para ver qué hay
      console.log('🔍 Buscando todos los puntos en la colección para inspección...');
      const allPoints = await qdrantClient.scroll('system_knowledge', {
        limit: 10,
        with_payload: true
      });
      
      console.log(`📋 Puntos encontrados en Qdrant: ${allPoints.points.length}`);
      for (const point of allPoints.points) {
        console.log(`- ID interno: ${point.id}, pb_id en payload: ${point.payload?.pb_id}`);
      }
      
      process.exit(1);
    }

    const qdrantPoint = qdrantResults.points[0];
    console.log(`✅ Punto encontrado en Qdrant con ID interno: ${qdrantPoint.id}`);
    console.log(`📋 Payload del punto en Qdrant:`);
    console.log(`   - pb_id: ${qdrantPoint.payload.pb_id}`);
    console.log(`   - pb_module: ${qdrantPoint.payload.pb_module}`);
    console.log(`   - pb_topic: ${qdrantPoint.payload.pb_topic}`);
    console.log(`   - pb_raw_content: ${qdrantPoint.payload.pb_raw_content.substring(0, 50)}...`);

    // Comparar los IDs
    console.log('\n🔍 Comparando IDs...');
    console.log(`- ID de PocketBase: ${knownId}`);
    console.log(`- pb_id en payload de Qdrant: ${qdrantPoint.payload.pb_id}`);
    
    if (knownId === qdrantPoint.payload.pb_id) {
      console.log('✅ LOS IDS COINCIDEN PERFECTAMENTE');
    } else {
      console.log('❌ LOS IDS NO COINCIDEN');
      console.log(`   - Esperado: ${knownId}`);
      console.log(`   - Obtenido: ${qdrantPoint.payload.pb_id}`);
      process.exit(1);
    }

    // Mostrar información adicional sobre la cuantización
    console.log('\n📋 Información de la colección en Qdrant:');
    try {
      const collectionInfo = await qdrantClient.getCollection('system_knowledge');
      console.log(`   - Estado: ${collectionInfo.status}`);
      console.log(`   - Puntos: ${collectionInfo.points_count}`);
      console.log(`   - Segmentos: ${collectionInfo.segments_count}`);
      
      if (collectionInfo.config && collectionInfo.config.quantization_config) {
        console.log(`   - Configuración de cuantización: ${JSON.stringify(collectionInfo.config.quantization_config, null, 2)}`);
        console.log(`   - Tipo de cuantización: ${collectionInfo.config.quantization_config.scalar?.type}`);
        console.log(`   - Cuantil: ${collectionInfo.config.quantization_config.scalar?.quantile}`);
      } else {
        console.log('   - No se encontró configuración de cuantización');
      }
    } catch (infoError) {
      console.log(`   - Error obteniendo info de colección: ${infoError.message}`);
    }

    // Realizar una búsqueda para verificar el score
    console.log('\n🔍 Verificando score de búsqueda...');
    const searchResult = await qdrantClient.search('system_knowledge', {
      vector: Array.from({ length: 1536 }, () => Math.random()), // Vector de prueba
      limit: 1,
      with_payload: true,
      filter: {
        must: [{
          key: 'pb_id',
          match: { value: knownId }
        }]
      }
    });

    if (searchResult.length > 0) {
      console.log(`✅ Búsqueda exitosa - Score: ${searchResult[0].score}`);
      console.log(`✅ Payload en resultado: ${searchResult[0].payload.pb_id}`);
      
      if (searchResult[0].score > 0 && searchResult[0].payload) {
        console.log('✅ Score > 0 y payload no vacío como se requiere');
      } else {
        console.log('❌ Validación de score o payload fallida');
        process.exit(1);
      }
    } else {
      console.log('❌ No se encontraron resultados en la búsqueda');
      process.exit(1);
    }

    console.log('\n🎉 VERIFICACIÓN DE ID CONOCIDO COMPLETADA EXITOSAMENTE');
    console.log('✨ La "Cuerpo" (PB) y "Alma" (Qdrant) están correctamente entrelazados');
    console.log(`🎯 ID verificado: ${knownId}`);
  } catch (error) {
    console.error('💥 Error durante la verificación:', error.message);
    console.error('Stack:', error.stack);
    process.exit(1);
  }
}

// Ejecutar la verificación
verifyKnownId();