/**
 * inspect-record-structure.js
 * 
 * Script para inspeccionar la estructura de un registro
 */

import PocketBase from 'pocketbase/cjs';

async function inspectRecordStructure() {
  const pb = new PocketBase('http://localhost:8090');

  try {
    // Autenticar en PocketBase
    console.log('🔐 Autenticando en PocketBase...');
    await pb.admins.authWithPassword(
      process.env.PB_ADMIN_EMAIL || 'admin@pizzaproject.local',
      process.env.PB_ADMIN_PASSWORD || 'SuperSecurePassword123!'
    );
    console.log('✅ Autenticación en PocketBase exitosa');

    // Obtener un registro para inspeccionar su estructura
    console.log('📋 Inspeccionando la estructura de un registro...');
    const pbRecords = await pb.collection('system_knowledge').getFullList();
    
    if (pbRecords.length > 0) {
      const sampleRecord = pbRecords[0];
      console.log('Estructura del primer registro:');
      console.log(JSON.stringify(sampleRecord, null, 2));
    }

  } catch (error) {
    console.error('💥 Error:', error.message);
    process.exit(1);
  }
}

// Ejecutar la función
inspectRecordStructure();