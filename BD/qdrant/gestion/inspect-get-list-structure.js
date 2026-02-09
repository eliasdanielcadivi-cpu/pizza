/**
 * inspect-get-list-structure.js
 * 
 * Script para inspeccionar la estructura usando getList
 */

import PocketBase from 'pocketbase/cjs';

async function inspectGetListStructure() {
  const pb = new PocketBase('http://localhost:8090');

  try {
    // Autenticar en PocketBase
    console.log('🔐 Autenticando en PocketBase...');
    await pb.admins.authWithPassword(
      process.env.PB_ADMIN_EMAIL || 'admin@pizzaproject.local',
      process.env.PB_ADMIN_PASSWORD || 'SuperSecurePassword123!'
    );
    console.log('✅ Autenticación en PocketBase exitosa');

    // Obtener registros usando getList para ver los campos especiales
    console.log('📋 Inspeccionando la estructura usando getList...');
    const pbRecords = await pb.collection('system_knowledge').getList(1, 10); // Obtener hasta 10 registros
    
    console.log(`Se encontraron ${pbRecords.totalItems} registros:`);
    for (const record of pbRecords.items) {
      console.log(`- ID: ${record.id}, Created: ${record.created}, Updated: ${record.updated}`);
    }

  } catch (error) {
    console.error('💥 Error:', error.message);
    process.exit(1);
  }
}

// Ejecutar la función
inspectGetListStructure();