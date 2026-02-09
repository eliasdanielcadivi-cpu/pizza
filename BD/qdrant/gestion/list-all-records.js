/**
 * list-all-records.js
 * 
 * Script para listar todos los registros y sus fechas
 */

import PocketBase from 'pocketbase/cjs';

async function listAllRecords() {
  const pb = new PocketBase('http://localhost:8090');

  try {
    // Autenticar en PocketBase
    console.log('🔐 Autenticando en PocketBase...');
    await pb.admins.authWithPassword(
      process.env.PB_ADMIN_EMAIL || 'admin@pizzaproject.local',
      process.env.PB_ADMIN_PASSWORD || 'SuperSecurePassword123!'
    );
    console.log('✅ Autenticación en PocketBase exitosa');

    // Obtener todos los registros de PocketBase
    console.log('📋 Obteniendo todos los registros de system_knowledge...');
    const pbRecords = await pb.collection('system_knowledge').getFullList();
    
    console.log(`\nSe encontraron ${pbRecords.length} registros:`);
    for (const record of pbRecords) {
      console.log(`- ID: ${record.id}, Fecha: ${record.created}, Contenido: ${record.raw_content.substring(0, 50)}...`);
    }

    // Encontrar el registro más reciente basado en la fecha de creación
    if (pbRecords.length > 0) {
      let latestPBRecord = pbRecords[0];
      for (const record of pbRecords) {
        if (new Date(record.created) > new Date(latestPBRecord.created)) {
          latestPBRecord = record;
        }
      }
      
      console.log(`\n✅ Registro más reciente: ID ${latestPBRecord.id}, Fecha: ${latestPBRecord.created}`);
    }

  } catch (error) {
    console.error('💥 Error:', error.message);
    process.exit(1);
  }
}

// Ejecutar la función
listAllRecords();