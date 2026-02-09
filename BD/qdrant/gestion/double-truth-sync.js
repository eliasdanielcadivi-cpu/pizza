/**
 * double-truth-sync.js
 * 
 * Lógica Operativa:
 * 1. Crea un registro en PocketBase (Colección system_knowledge).
 * 2. Toma el ID devuelto por PocketBase.
 * 3. Inserta el vector correspondiente en Qdrant usando ese ID como ancla.
 * 4. Validación Perspicaz: Consulta ambos sistemas y confirma que el "Cuerpo" (PB) y el "Alma" (Qdrant) están entrelazados.
 */

import PocketBase from 'pocketbase/cjs';
import { QdrantClient } from '@qdrant/js-client-rest';

// Configurar clientes
const pb = new PocketBase(process.env.POCKETBASE_URL || 'http://localhost:8090');
const qdrantClient = new QdrantClient({
  url: process.env.QDRANT_URL || 'http://localhost:6333',
});

// Constantes
const PB_COLLECTION_NAME = 'system_knowledge';
const QDRANT_COLLECTION_NAME = 'system_knowledge';  // Usar el mismo nombre que la colección de PocketBase para mantener consistencia

async function synchronizeDoubleTruth() {
  console.log('🔗 Iniciando proceso de sincronización de Doble Verdad (PB + Qdrant)...');

  try {
    // Autenticar en PocketBase
    console.log('🔐 Autenticando en PocketBase...');
    await pb.admins.authWithPassword(
      process.env.PB_ADMIN_EMAIL || 'admin@pizzaproject.local',
      process.env.PB_ADMIN_PASSWORD || 'SuperSecurePassword123!'
    );
    console.log('✅ Autenticación en PocketBase exitosa');

    // 1. Crear un registro en PocketBase (Colección system_knowledge)
    console.log(`📦 Creando registro en PocketBase en la colección: ${PB_COLLECTION_NAME}`);
    
    const pbRecordData = {
      module: 'double-truth-test',
      topic: 'Sincronización PB-Qdrant',
      raw_content: 'Este es un registro de prueba para verificar la sincronización entre PocketBase y Qdrant. ' +
                  'Este contenido tiene más de 100 caracteres como se requiere en el protocolo de validación perspicaz. ' +
                  'La integración debe garantizar que ambos sistemas estén perfectamente sincronizados y comunicados.',
      verified: false
    };

    const pbRecord = await pb.collection(PB_COLLECTION_NAME).create(pbRecordData);
    console.log(`✅ Registro creado en PocketBase con ID: ${pbRecord.id}`);

    // 2. Tomar el ID devuelto por PocketBase
    const pbId = pbRecord.id;
    console.log(`🆔 ID de PocketBase obtenido: ${pbId}`);

    // 3. Insertar el vector correspondiente en Qdrant usando ese ID como ancla
    console.log(`📥 Insertando vector en Qdrant en la colección: ${QDRANT_COLLECTION_NAME}`);
    
    // Verificar si la colección existe, si no, crearla
    try {
      await qdrantClient.getCollection(QDRANT_COLLECTION_NAME);
      console.log(`✅ Colección ${QDRANT_COLLECTION_NAME} ya existe`);
    } catch (error) {
      console.log(`📦 Creando colección ${QDRANT_COLLECTION_NAME} en Qdrant...`);
      
      await qdrantClient.createCollection(QDRANT_COLLECTION_NAME, {
        vectors: {
          size: 1536, // Tamaño típico para embeddings OpenAI
          distance: 'Cosine',
        },
        optimizers_config: {
          memmap_threshold: 20000,
          indexing_threshold: 20000,
        },
        on_disk_payload: true,
        quantization_config: {
          scalar: {
            type: 'int8',
            quantile: 0.99,
            always_ram: true
          }
        }
      });
      
      console.log(`✅ Colección ${QDRANT_COLLECTION_NAME} creada exitosamente`);
    }

    // Generar vector de prueba (en una implementación real, este vector vendría de un modelo de embeddings)
    const testVector = Array.from({ length: 1536 }, () => Math.random());

    // Convertir el ID de PocketBase a un ID numérico para Qdrant
    // Qdrant solo acepta IDs numéricos, pero mantenemos el ID original en el payload
    // Vamos a usar un hash numérico del ID de PocketBase para mantener unicidad
    const hashId = Array.from(pbId).reduce((acc, char) => acc + char.charCodeAt(0), 0);

    // Preparar el punto para Qdrant manteniendo la relación con PocketBase
    const qdrantPoint = {
      id: hashId,  // Usar ID numérico generado a partir del ID de PocketBase
      vector: testVector,
      payload: {
        pb_id: pbId,  // Incluir el ID original de PocketBase en el payload (clave para la validación)
        pb_module: pbRecord.module,
        pb_topic: pbRecord.topic,
        pb_raw_content: pbRecord.raw_content,
        pb_verified: pbRecord.verified,
        pb_created_at: pbRecord.created,
        pb_updated_at: pbRecord.updated,
        source_system: 'pocketbase',
        sync_timestamp: new Date().toISOString(),
        metadata: {
          module: pbRecord.module,
          topic: pbRecord.topic,
          verified: pbRecord.verified
        }
      }
    };

    // Insertar el punto en Qdrant
    await qdrantClient.upsert(QDRANT_COLLECTION_NAME, {
      wait_result: true,
      points: [qdrantPoint],
    });

    console.log(`✅ Vector insertado en Qdrant con ID de anclaje: ${pbId}`);

    // 4. Validación Perspicaz: Consultar ambos sistemas y confirmar entrelazado
    console.log('🔍 Realizando validación perspicaz de entrelazado...');

    // Validar que el registro exista en PocketBase
    console.log('📋 Validando registro en PocketBase...');
    const pbValidation = await pb.collection(PB_COLLECTION_NAME).getOne(pbId);
    if (!pbValidation || pbValidation.id !== pbId) {
      throw new Error(`❌ Validación fallida: Registro no encontrado o ID no coincide en PocketBase`);
    }
    console.log(`✅ Registro validado en PocketBase: ${pbValidation.id}`);

    // Validar que el punto exista en Qdrant con el ID correcto (buscando por pb_id en el payload)
    console.log('📋 Validando punto en Qdrant...');
    // Como Qdrant no permite IDs alfanuméricos, buscamos por el pb_id en el payload
    const qdrantValidation = await qdrantClient.scroll(QDRANT_COLLECTION_NAME, {
      limit: 1,
      with_payload: true,
      filter: {
        must: [{
          key: 'pb_id',
          match: { value: pbId }
        }]
      }
    });

    if (!qdrantValidation || qdrantValidation.points.length === 0) {
      throw new Error(`❌ Validación fallida: Punto no encontrado en Qdrant con pb_id: ${pbId}`);
    }

    const qdrantPointData = qdrantValidation.points[0];
    if (!qdrantPointData.payload || qdrantPointData.payload.pb_id !== pbId) {
      throw new Error(`❌ Validación fallida: pb_id en payload no coincide con el ID de PocketBase`);
    }

    console.log(`✅ Punto validado en Qdrant con ID interno: ${qdrantPointData.id}`);
    console.log(`✅ Payload contiene ID correcto de PocketBase: ${qdrantPointData.payload.pb_id}`);

    // Realizar una búsqueda para confirmar funcionalidad
    console.log('🔍 Realizando búsqueda de prueba para confirmar funcionalidad...');
    const searchResult = await qdrantClient.search(QDRANT_COLLECTION_NAME, {
      vector: testVector,
      limit: 1,
      with_payload: true,
      filter: {
        must: [{
          key: 'pb_id',
          match: { value: pbId }
        }]
      }
    });

    if (searchResult.length === 0) {
      throw new Error(`❌ Búsqueda fallida: No se encontró el punto con pb_id: ${pbId}`);
    }

    console.log(`✅ Búsqueda exitosa: Se encontró el punto con pb_id: ${searchResult[0].payload.pb_id}`);
    console.log(`✅ Score de búsqueda: ${searchResult[0].score}`);

    // Validación final: "Cuerpo" (PB) y "Alma" (Qdrant) están entrelazados
    console.log('\n🎊 ¡VALIDACIÓN DE DOBLE VERDAD EXITOSA! 🎊');
    console.log(`🔗 Cuerpo (PocketBase): Registro con ID ${pbId} existe y es accesible`);
    console.log(`🔗 Alma (Qdrant): Vector con ID ${pbId} existe y contiene referencia cruzada`);
    console.log(`✨ Ambos sistemas están entrelazados correctamente`);

  } catch (error) {
    console.error('💥 Error durante la sincronización de Doble Verdad:', error.message);
    console.error('Stack trace:', error.stack);
    process.exit(1);
  }
}

// Ejecutar la sincronización
synchronizeDoubleTruth();