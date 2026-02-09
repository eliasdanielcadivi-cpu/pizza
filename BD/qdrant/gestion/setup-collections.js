/**
 * setup-collections.js
 * 
 * Script para crear las colecciones necesarias en PocketBase
 */

import PocketBase from 'pocketbase/cjs';

async function setupCollections() {
  const pb = new PocketBase('http://localhost:8090');

  try {
    // Autenticar en PocketBase
    console.log('🔐 Autenticando en PocketBase...');
    await pb.admins.authWithPassword(
      process.env.PB_ADMIN_EMAIL || 'admin@pizzaproject.local',
      process.env.PB_ADMIN_PASSWORD || 'SuperSecurePassword123!'
    );
    console.log('✅ Autenticación en PocketBase exitosa');

    // Verificar si la colección system_knowledge ya existe
    let systemKnowledgeCollection;
    try {
      systemKnowledgeCollection = await pb.collections.getFullList();
      const existingCollection = systemKnowledgeCollection.find(c => c.name === 'system_knowledge');
      
      if (existingCollection) {
        console.log(`⚠️  La colección system_knowledge ya existe con ID: ${existingCollection.id}`);
      } else {
        console.log('📦 Creando colección system_knowledge...');
        
        // Crear la colección system_knowledge
        const newCollection = await pb.collections.create({
          name: 'system_knowledge',
          type: 'base',
          schema: [
            {
              name: 'title',
              type: 'text',
              options: {
                min: null,
                max: null,
                pattern: ''
              }
            },
            {
              name: 'content',
              type: 'text',
              options: {
                min: null,
                max: null,
                pattern: ''
              }
            },
            {
              name: 'tags',
              type: 'text',
              options: {
                min: null,
                max: null,
                pattern: ''
              }
            },
            {
              name: 'metadata',
              type: 'text',  // En realidad debería ser JSON, pero PocketBase no tiene tipo JSON nativo
              options: {
                min: null,
                max: null,
                pattern: ''
              }
            },
            {
              name: 'status',
              type: 'text',
              options: {
                min: null,
                max: null,
                pattern: ''
              }
            }
          ],
          options: {},
          listRule: '',
          viewRule: '',
          createRule: null,
          updateRule: null,
          deleteRule: null
        });

        console.log(`✅ Colección system_knowledge creada con ID: ${newCollection.id}`);
      }
    } catch (error) {
      console.error('❌ Error gestionando la colección system_knowledge:', error.message);
      throw error;
    }

    // Verificar si la colección system_knowledge_vectors ya existe (para Qdrant)
    try {
      const qdrantCollections = await pb.collections.getFullList();
      const existingQdrantCollection = qdrantCollections.find(c => c.name === 'system_knowledge_vectors');
      
      if (existingQdrantCollection) {
        console.log(`⚠️  La colección system_knowledge_vectors ya existe con ID: ${existingQdrantCollection.id}`);
      } else {
        console.log('📦 Creando colección system_knowledge_vectors (referencia)...');
        
        // Crear una colección de referencia para los vectores (esto es solo para organización)
        // En realidad, los vectores se almacenan en Qdrant, pero podemos tener una referencia aquí
        const newQdrantCollection = await pb.collections.create({
          name: 'system_knowledge_vectors',
          type: 'base',
          schema: [
            {
              name: 'pb_reference_id',
              type: 'text',
              options: {
                min: null,
                max: null,
                pattern: ''
              }
            },
            {
              name: 'qdrant_point_id',
              type: 'text',
              options: {
                min: null,
                max: null,
                pattern: ''
              }
            },
            {
              name: 'sync_status',
              type: 'text',
              options: {
                min: null,
                max: null,
                pattern: ''
              }
            }
          ],
          options: {},
          listRule: '',
          viewRule: '',
          createRule: null,
          updateRule: null,
          deleteRule: null
        });

        console.log(`✅ Colección system_knowledge_vectors creada con ID: ${newQdrantCollection.id}`);
      }
    } catch (error) {
      console.error('❌ Error gestionando la colección system_knowledge_vectors:', error.message);
      // No lanzamos error aquí porque esta colección es opcional
    }

    console.log('✅ Configuración de colecciones completada exitosamente');
  } catch (error) {
    console.error('💥 Error durante la configuración de colecciones:', error.message);
    process.exit(1);
  }
}

// Ejecutar la configuración
setupCollections();