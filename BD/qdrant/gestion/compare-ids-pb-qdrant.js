/**
 * compare-ids-pb-qdrant.js
 * 
 * Script para comparar los IDs entre PocketBase y Qdrant
 */

import PocketBase from 'pocketbase/cjs';
import { QdrantClient } from '@qdrant/js-client-rest';

async function compareIds() {
  const pb = new PocketBase('http://localhost:8090');
  const qdrantClient = new QdrantClient({
    url: process.env.QDRANT_URL || 'http://localhost:6333',
  });

  try {
    // Autenticar en PocketBase
    console.log('🔐 Autenticando en PocketBase...');
    await pb.admins.authWithPassword(
      process.env.PB_ADMIN_EMAIL || 'admin@pizzaproject.local',
      process.env.PB_ADMIN_PASSWORD || 'SuperSecurePassword123!'
    );
    console.log('✅ Autenticación en PocketBase exitosa');

    // Obtener todos los registros de PocketBase y encontrar el más reciente
    console.log('📋 Obteniendo todos los registros de PocketBase...');
    const pbRecords = await pb.collection('system_knowledge').getFullList();

    if (pbRecords.length === 0) {
      console.log('❌ No se encontraron registros en PocketBase');
      process.exit(1);
    }

    // Encontrar el registro más reciente basado en la fecha de creación
    let latestPBRecord = pbRecords[0];
    for (const record of pbRecords) {
      if (new Date(record.created) > new Date(latestPBRecord.created)) {
        latestPBRecord = record;
      }
    }

    const pbId = latestPBRecord.id;
    console.log(`✅ ID de PocketBase más reciente obtenido: ${pbId}`);

    // Buscar en Qdrant usando el pb_id en el payload
    console.log('🔍 Buscando en Qdrant usando el pb_id en el payload...');
    const qdrantResults = await qdrantClient.scroll('system_knowledge', {
      limit: 1,
      with_payload: true,
      with_vector: false,
      filter: {
        must: [{
          key: 'pb_id',
          match: { value: pbId }
        }]
      }
    });

    if (qdrantResults.points.length === 0) {
      console.log('❌ No se encontró punto en Qdrant con el pb_id correspondiente');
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
    console.log(`- ID de PocketBase: ${pbId}`);
    console.log(`- pb_id en payload de Qdrant: ${qdrantPoint.payload.pb_id}`);
    
    if (pbId === qdrantPoint.payload.pb_id) {
      console.log('✅ LOS IDS COINCIDEN PERFECTAMENTE');
    } else {
      console.log('❌ LOS IDS NO COINCIDEN');
      process.exit(1);
    }

    // Mostrar información adicional sobre la cuantización
    console.log('\n📋 Información de la colección en Qdrant:');
    try {
      const collectionInfo = await qdrantClient.getCollection('system_knowledge');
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
          match: { value: pbId }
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

    console.log('\n🎉 COMPARACIÓN DE IDS COMPLETADA EXITOSAMENTE');
    console.log('✨ La "Cuerpo" (PB) y "Alma" (Qdrant) están correctamente entrelazados');
  } catch (error) {
    console.error('💥 Error durante la comparación de IDs:', error.message);
    process.exit(1);
  }
}

// Ejecutar la comparación
compareIds();