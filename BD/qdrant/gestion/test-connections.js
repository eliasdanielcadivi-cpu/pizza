/**
 * test-connections.js
 * 
 * Script para verificar que las conexiones a PocketBase y Qdrant están funcionando
 */

import PocketBase from 'pocketbase/cjs';
import { QdrantClient } from '@qdrant/js-client-rest';

async function testConnections() {
  console.log('🔍 Verificando conexiones a PocketBase y Qdrant...\n');

  // Probar conexión a PocketBase
  console.log('🔌 Probando conexión a PocketBase...');
  try {
    const pb = new PocketBase('http://localhost:8090');
    
    // Intentar obtener el estado de salud
    const healthResponse = await pb.send('/api/health', { method: 'GET' });
    console.log('✅ PocketBase está accesible:', healthResponse);
    
    // Intentar autenticarse
    try {
      const authData = await pb.admins.authWithPassword(
        'admin@pizzaproject.local',
        'SuperSecurePassword123!'
      );
      console.log('✅ Autenticación en PocketBase exitosa');
      console.log('👤 Usuario autenticado:', authData.record.email);
    } catch (authError) {
      console.log('⚠️  Autenticación fallida, pero servicio accesible:', authError.message);
    }
  } catch (pbError) {
    console.log('❌ Error conectando a PocketBase:', pbError.message);
  }

  console.log('');

  // Probar conexión a Qdrant
  console.log('🔌 Probando conexión a Qdrant...');
  try {
    const qdrantClient = new QdrantClient({
      url: 'http://localhost:6333',
    });
    
    // Intentar obtener información del cluster
    const info = await qdrantClient.api('GET', '/cluster');
    console.log('✅ Qdrant está accesible:', info);
    
    // Intentar listar colecciones
    const collections = await qdrantClient.getCollections();
    console.log('✅ Colecciones en Qdrant:', collections.collections.length);
  } catch (qdrantError) {
    console.log('❌ Error conectando a Qdrant:', qdrantError.message);
  }

  console.log('\n🏁 Verificación de conexiones completada.');
}

// Ejecutar la verificación
testConnections();