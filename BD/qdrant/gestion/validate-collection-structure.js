/**
 * validate-collection-structure.js
 * 
 * Script para validar la estructura de la colección system_knowledge
 */

import PocketBase from 'pocketbase/cjs';

async function validateCollectionStructure() {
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
    console.log(' Campos definidos:');
    sysKnowledgeCollection.schema.forEach(field => {
      console.log(`  - ${field.name} (${field.type}): ${JSON.stringify(field.options)}`);
    });

    // Intentar crear un registro con campos mínimos
    console.log('\n📝 Intentando crear un registro con campos mínimos...');
    try {
      const pbRecordData = {
        title: 'Registro de Prueba - Doble Verdad',
        content: 'Este es un registro de prueba para verificar la sincronización entre PocketBase y Qdrant.',
        tags: 'test,integration,synchronization',
        status: 'active'
      };

      // Si el campo metadata no es obligatorio, no lo incluimos o lo dejamos como string vacío
      // Si es obligatorio, lo incluimos como string vacío o con valores válidos
      
      // Verificar si metadata existe en el esquema
      const hasMetadataField = sysKnowledgeCollection.schema.some(field => field.name === 'metadata');
      if (hasMetadataField) {
        pbRecordData.metadata = '{}'; // Valor por defecto como string
      }

      const pbRecord = await pb.collection('system_knowledge').create(pbRecordData);
      console.log(`✅ Registro creado exitosamente con ID: ${pbRecord.id}`);
      
      // Mostrar el registro creado
      console.log('Contenido del registro creado:');
      console.log(JSON.stringify(pbRecord, null, 2));
    } catch (createError) {
      console.log('❌ Error al crear registro:', createError.message);
      
      // Intentar con un registro más simple
      console.log('\n📝 Intentando con un registro más simple...');
      try {
        const simpleRecord = await pb.collection('system_knowledge').create({
          title: 'Test',
          content: 'Test content'
        });
        console.log(`✅ Registro simple creado exitosamente con ID: ${simpleRecord.id}`);
      } catch (simpleError) {
        console.log('❌ Error con registro simple:', simpleError.message);
        
        // Listar registros existentes para ver el formato
        console.log('\n📋 Listando registros existentes...');
        try {
          const records = await pb.collection('system_knowledge').getFullList({
            sort: '-created'
          });
          
          if (records.length > 0) {
            console.log(`Encontrados ${records.length} registros. Ejemplo:`);
            console.log(JSON.stringify(records[0], null, 2));
          } else {
            console.log('No hay registros existentes en la colección.');
          }
        } catch (listError) {
          console.log('❌ Error al listar registros:', listError.message);
        }
      }
    }

  } catch (error) {
    console.error('💥 Error durante la validación:', error.message);
    process.exit(1);
  }
}

// Ejecutar la validación
validateCollectionStructure();