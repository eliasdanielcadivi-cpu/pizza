/**
 * debug-collection-structure.js
 * 
 * Script para depurar la estructura de la colección system_knowledge
 */

import PocketBase from 'pocketbase/cjs';

async function debugCollectionStructure() {
  const pb = new PocketBase('http://localhost:8090');

  try {
    // Autenticar en PocketBase
    console.log('🔐 Autenticando en PocketBase...');
    await pb.admins.authWithPassword(
      process.env.PB_ADMIN_EMAIL || 'admin@pizzaproject.local',
      process.env.PB_ADMIN_PASSWORD || 'SuperSecurePassword123!'
    );
    console.log('✅ Autenticación en PocketBase exitosa');

    // Obtener información sobre la colección system_knowledge
    console.log('📋 Obteniendo información de la colección system_knowledge...');
    const collectionInfo = await pb.collections.getFullList();
    const sysKnowledgeCollection = collectionInfo.find(c => c.name === 'system_knowledge');
    
    if (!sysKnowledgeCollection) {
      console.log('❌ Colección system_knowledge no encontrada');
      return;
    }
    
    console.log(`✅ Colección encontrada: ${sysKnowledgeCollection.name} (ID: ${sysKnowledgeCollection.id})`);
    console.log('Información completa de la colección:');
    console.log(JSON.stringify(sysKnowledgeCollection, null, 2));

    // Intentar crear un registro con campos mínimos
    console.log('\n📝 Intentando crear un registro con campos conocidos...');
    try {
      // Crear un registro basado en la estructura real
      const pbRecordData = {};
      
      // Agregar campos según el esquema
      if (sysKnowledgeCollection.schema) {
        for (const field of sysKnowledgeCollection.schema) {
          switch (field.name) {
            case 'title':
              pbRecordData[field.name] = 'Registro de Prueba - Doble Verdad';
              break;
            case 'content':
              pbRecordData[field.name] = 'Este es un registro de prueba para verificar la sincronización entre PocketBase y Qdrant.';
              break;
            case 'tags':
              pbRecordData[field.name] = 'test,integration,synchronization';
              break;
            case 'status':
              pbRecordData[field.name] = 'active';
              break;
            case 'metadata':
              pbRecordData[field.name] = '{"source": "double_truth_test"}';
              break;
            default:
              // Para otros campos, usar valores por defecto según el tipo
              if (field.type === 'text') {
                pbRecordData[field.name] = `Valor por defecto para ${field.name}`;
              } else if (field.type === 'number') {
                pbRecordData[field.name] = 0;
              } else if (field.type === 'bool') {
                pbRecordData[field.name] = false;
              }
              break;
          }
        }
      }

      console.log('Datos que se van a enviar:', JSON.stringify(pbRecordData, null, 2));
      
      const pbRecord = await pb.collection('system_knowledge').create(pbRecordData);
      console.log(`✅ Registro creado exitosamente con ID: ${pbRecord.id}`);
      
      // Mostrar el registro creado
      console.log('Contenido del registro creado:');
      console.log(JSON.stringify(pbRecord, null, 2));
    } catch (createError) {
      console.log('❌ Error al crear registro:', createError.message);
      console.log('Stack:', createError.stack);
    }

  } catch (error) {
    console.error('💥 Error durante la validación:', error.message);
    console.error('Stack:', error.stack);
    process.exit(1);
  }
}

// Ejecutar la validación
debugCollectionStructure();