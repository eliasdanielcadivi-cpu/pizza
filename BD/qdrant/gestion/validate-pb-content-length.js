/**
 * validate-pb-content-length.js
 * 
 * Script para verificar que el contenido en PocketBase tenga más de 100 caracteres
 */

import PocketBase from 'pocketbase/cjs';

async function validatePBContentLength() {
  const pb = new PocketBase('http://localhost:8090');

  try {
    // Autenticar en PocketBase
    console.log('🔐 Autenticando en PocketBase...');
    await pb.admins.authWithPassword(
      process.env.PB_ADMIN_EMAIL || 'admin@pizzaproject.local',
      process.env.PB_ADMIN_PASSWORD || 'SuperSecurePassword123!'
    );
    console.log('✅ Autenticación en PocketBase exitosa');

    // Obtener registros recientes de system_knowledge
    console.log('📋 Obteniendo registros de system_knowledge...');
    const records = await pb.collection('system_knowledge').getFullList();

    if (records.length === 0) {
      console.log('❌ No se encontraron registros en system_knowledge');
      process.exit(1);
    }

    // Ordenar por fecha de creación (más reciente primero) y tomar el primero
    const sortedRecords = records.sort((a, b) => new Date(b.created) - new Date(a.created));
    const latestRecord = sortedRecords[0];
    console.log(`✅ Registro encontrado: ID ${latestRecord.id}`);
    
    // Verificar la longitud del contenido
    const contentLength = latestRecord.raw_content ? latestRecord.raw_content.length : 0;
    console.log(`📏 Longitud de raw_content: ${contentLength} caracteres`);
    console.log(`📄 Contenido: "${latestRecord.raw_content.substring(0, 100)}..."`);
    
    if (contentLength > 100) {
      console.log('✅ El contenido tiene más de 100 caracteres como se requiere');
    } else {
      console.log('❌ El contenido NO tiene más de 100 caracteres');
      process.exit(1);
    }

    // Verificar otros campos también
    console.log('\n📋 Verificación de otros campos:');
    console.log(`- module: ${latestRecord.module} (${latestRecord.module.length} chars)`);
    console.log(`- topic: ${latestRecord.topic} (${latestRecord.topic.length} chars)`);
    console.log(`- verified: ${latestRecord.verified}`);
    console.log(`- created: ${latestRecord.created}`);

    console.log('\n🎉 Validación de contenido en PocketBase completada exitosamente');
  } catch (error) {
    console.error('💥 Error durante la validación:', error.message);
    process.exit(1);
  }
}

// Ejecutar la validación
validatePBContentLength();