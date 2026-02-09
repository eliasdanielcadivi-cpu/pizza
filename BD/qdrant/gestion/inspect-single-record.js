/**
 * inspect-single-record.js
 * 
 * Script para inspeccionar un solo registro
 */

import PocketBase from 'pocketbase/cjs';

async function inspectSingleRecord() {
  const pb = new PocketBase('http://localhost:8090');

  try {
    // Autenticar en PocketBase
    console.log('🔐 Autenticando en PocketBase...');
    await pb.admins.authWithPassword(
      process.env.PB_ADMIN_EMAIL || 'admin@pizzaproject.local',
      process.env.PB_ADMIN_PASSWORD || 'SuperSecurePassword123!'
    );
    console.log('✅ Autenticación en PocketBase exitosa');

    // Obtener un registro individual para ver si tiene los campos especiales
    console.log('📋 Inspeccionando un registro individual...');
    const pbRecord = await pb.collection('system_knowledge').getFirstListItem('id != ""'); // Obtener cualquier registro
    
    console.log('Estructura del registro individual:');
    console.log(JSON.stringify(pbRecord, null, 2));

  } catch (error) {
    console.error('💥 Error:', error.message);
    process.exit(1);
  }
}

// Ejecutar la función
inspectSingleRecord();