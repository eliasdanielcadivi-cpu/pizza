const axios = require('axios');
const { v5: uuidv5, NIL: NIL_UUID } = require('uuid');
const PocketBase = require('pocketbase/cjs'); // Import PocketBase JS SDK

// --- Configuración Inicial ---
const POCKETBASE_URL = process.env.POCKETBASE_URL || 'http://pocketbase:8090';
const VECTOR_FACTORY_URL = process.env.VECTOR_FACTORY_URL || 'http://vector-factory:8001/vectorize';
const QDRANT_URL = process.env.QDRANT_URL || 'http://qdrant:6333';
const QDRANT_COLLECTION = process.env.QDRANT_COLLECTION || 'pizza_vectors_v7';
const POCKETBASE_COLLECTION = process.env.POCKETBASE_COLLECTION || 'knowledge_base_mirror';
const PB_ADMIN_EMAIL = process.env.POCKETBASE_ADMIN_EMAIL;
const PB_ADMIN_PASSWORD = process.env.POCKETBASE_ADMIN_PASSWORD;

// UUID Namespace para consistencia con la implementación de Python
const DNS_NAMESPACE = '6ba7b810-9dad-11d1-80b4-00c04fd430c8';

/**
 * Función de logging simple
 * @param {string} level - Nivel de log (INFO, ERROR, WARN)
 * @param {string} message - Mensaje a loggear
 * @param {object} [data] - Datos adicionales
 */
function log(level, message, data) {
    const timestamp = new Date().toISOString();
    const logData = { timestamp, level, message, ...data };
    console.log(JSON.stringify(logData));
}

/**
 * Lee todo el contenido de stdin.
 * @returns {Promise<string>}
 */
function readStdin() {
    return new Promise((resolve, reject) => {
        let data = '';
        process.stdin.setEncoding('utf8');
        process.stdin.on('readable', () => {
            let chunk;
            while ((chunk = process.stdin.read()) !== null) {
                data += chunk;
            }
        });
        process.stdin.on('end', () => {
            resolve(data);
        });
        process.stdin.on('error', reject);
    });
}

// --- Funciones de Interacción con Servicios ---

/**
 * Se autentica con PocketBase como administrador usando el SDK.
 * @param {PocketBase} pbClient - Instancia del cliente PocketBase SDK.
 * @returns {Promise<boolean>} True si la autenticación fue exitosa.
 */
async function authenticatePocketBase(pbClient) {
    if (!PB_ADMIN_EMAIL || !PB_ADMIN_PASSWORD) {
        log('INFO', 'No se proporcionaron credenciales de administrador de PocketBase. Procediendo sin autenticación (no recomendado).');
        return false; // o lanzar error si la autenticación es obligatoria
    }

    try {
        log('INFO', `Autenticando con PocketBase SDK como admin: ${PB_ADMIN_EMAIL}`);
        await pbClient.admins.authWithPassword(PB_ADMIN_EMAIL, PB_ADMIN_PASSWORD);
        if (pbClient.authStore.isValid) {
            log('INFO', 'Autenticación con PocketBase SDK exitosa.');
            return true;
        } else {
            log('WARN', 'Autenticación con PocketBase SDK fallida, authStore no es válido.');
            return false;
        }
    } catch (error) {
        log('ERROR', 'Error de autenticación con PocketBase SDK.', {
            message: error.message,
            originalError: error.originalError?.response?.data
        });
        return false;
    }
}

/**
 * Asegura que la colección `knowledge_base_mirror` exista en PocketBase usando el SDK.
 * @param {PocketBase} pbClient - Instancia del cliente PocketBase SDK.
 * @returns {Promise<boolean>} True si la colección existe o fue creada exitosamente.
 */
async function ensurePocketbaseCollection(pbClient) {
    try {
        log('INFO', `Verificando la existencia de la colección '${POCKETBASE_COLLECTION}' en PocketBase (vía SDK)...`);
        await pbClient.collections.getOne(POCKETBASE_COLLECTION);
        log('INFO', `La colección '${POCKETBASE_COLLECTION}' ya existe.`);
        return true;
    } catch (error) {
        // PocketBase SDK returns an error object with a 'status' property for HTTP errors
        if (error.status === 404) {
            log('WARN', `La colección '${POCKETBASE_COLLECTION}' no existe. Intentando crearla (vía SDK)...`);
            const schema = {
                name: POCKETBASE_COLLECTION,
                type: 'base',
                schema: [
                    { name: 'anchor_uuid', type: 'text', required: true, options: { "pattern": "[a-f0-9-]+" } },
                    { name: 'title', type: 'text', required: false },
                    { name: 'content', type: 'text', required: false },
                    { name: 'category', type: 'text', required: false },
                    { name: 'tags', type: 'json', required: false },
                ],
                // Reglas por defecto si no se especifican en el SDK, se asumen privadas
                listRule: null, 
                viewRule: null,
                createRule: null, 
                updateRule: null,
                deleteRule: null,
            };
            try {
                await pbClient.collections.create(schema);
                log('INFO', `Colección '${POCKETBASE_COLLECTION}' creada exitosamente.`);
                return true;
            } catch (createError) {
                log('ERROR', `Error al crear la colección '${POCKETBASE_COLLECTION}' (vía SDK).`, {
                    message: createError.message,
                    originalError: createError.originalError?.response?.data
                });
                return false;
            }
        } else {
            log('ERROR', `Error al verificar la colección '${POCKETBASE_COLLECTION}' (vía SDK).`, {
                message: error.message,
                originalError: error.originalError?.response?.data
            });
            return false;
        }
    }
}

/**
 * Realiza un UPSERT en PocketBase usando el SDK.
 * @param {PocketBase} pbClient - Instancia del cliente PocketBase SDK.
 * @param {string} anchorUuid 
 * @param {object} payload 
 * @returns {Promise<string|null>} El ID del registro.
 */
async function upsertToPocketBase(pbClient, anchorUuid, payload) {
    try {
        log('INFO', `Buscando registro en PocketBase con anchor_uuid: ${anchorUuid} (vía SDK)...`);
        let record;
        try {
            // SDK se encarga del filtro y la autenticación
            record = await pbClient.collection(POCKETBASE_COLLECTION).getFirstListItem(`anchor_uuid='${anchorUuid}'`);
            log('INFO', `Registro encontrado con ID: ${record.id}. Actualizando (vía SDK)...`);
            // El payload para update no necesita anchor_uuid si ya se usa para buscar
            const updatedRecord = await pbClient.collection(POCKETBASE_COLLECTION).update(record.id, payload);
            log('INFO', `PocketBase: Registro ${updatedRecord.id} actualizado con éxito (vía SDK).`);
            return updatedRecord.id;
        } catch (error) {
            // SDK devuelve error si no se encuentra el elemento
            if (error.status === 404) {
                log('INFO', 'Registro no encontrado. Creando nuevo registro (vía SDK)...');
                const fullPayload = { ...payload, anchor_uuid: anchorUuid };
                const createdRecord = await pbClient.collection(POCKETBASE_COLLECTION).create(fullPayload);
                log('INFO', `PocketBase: Nuevo registro creado con ID: ${createdRecord.id} (vía SDK).`);
                return createdRecord.id;
            }
            throw error; // Relanzar otros errores 
        }
    } catch (error) {
        log('ERROR', 'Error durante el UPSERT a PocketBase (vía SDK).', {
            message: error.message,
            originalError: error.originalError?.response?.data
        });
        return null;
    }
}


/**
 * Obtiene el vector desde vector-factory.
 * @param {object} payload 
 * @returns {Promise<number[]|null>}
 */
async function getVector(payload) {
    const textToVectorize = Object.values(payload).filter(v => v).join(' ');
    try {
        log('INFO', `Enviando texto a vector-factory para embedding: "${textToVectorize.substring(0, 100)}..."`);
        const response = await axios.post(VECTOR_FACTORY_URL, { text: textToVectorize }, { timeout: 30000 });
        const vector = response.data?.vector;
        if (vector) {
            log('INFO', `Vector recibido de vector-factory (dim: ${vector.length}).`);
            return vector;
        } else {
            log('ERROR', "La respuesta de vector-factory no contiene un 'vector'.");
            return null;
        }
    } catch (error) {
        log('ERROR', 'Error obteniendo vector de vector-factory.', {
            status: error.response?.status,
            data: error.response?.data,
            message: error.message
        });
        return null;
    }
}

/**
 * Asegura que la colección de Qdrant exista.
 * @param {number} vectorSize - La dimensionalidad de los vectores.
 */
async function ensureQdrantCollection(vectorSize) {
    const collectionUrl = `${QDRANT_URL}/collections/${QDRANT_COLLECTION}`;
    try {
        log('INFO', `Verificando la existencia de la colección '${QDRANT_COLLECTION}' en Qdrant...`);
        await axios.get(collectionUrl);
        log('INFO', `La colección '${QDRANT_COLLECTION}' ya existe.`);
        return true;
    } catch (error) {
        if (error.response && error.response.status === 404) {
            log('WARN', `La colección '${QDRANT_COLLECTION}' no existe. Intentando crearla...`);
            try {
                const createPayload = {
                    vectors: {
                        size: vectorSize,
                        distance: "Cosine"
                    }
                };
                await axios.put(collectionUrl, createPayload);
                log('INFO', `Colección '${QDRANT_COLLECTION}' creada exitosamente con tamaño de vector ${vectorSize}.`);
                return true;
            } catch (createError) {
                log('ERROR', `Error al crear la colección '${QDRANT_COLLECTION}'.`, {
                    status: createError.response?.status,
                    data: createError.response?.data
                });
                return false;
            }
        } else {
            log('ERROR', 'Error al verificar la colección de Qdrant.', {
                status: error.response?.status,
                data: error.response?.data
            });
            return false;
        }
    }
}

/**
 * Realiza un UPSERT en Qdrant.
 * @param {string} pointId 
 * @param {number[]} vector 
 * @param {object} payload 
 */
async function upsertToQdrant(pointId, vector, payload) {
    const apiUrl = `${QDRANT_URL}/collections/${QDRANT_COLLECTION}/points`;
    const qdrantId = uuidv5(pointId, DNS_NAMESPACE);

    const qdrantPayload = {
        points: [{
            id: qdrantId,
            vector: vector,
            payload: payload
        }]
    };

    try {
        log('INFO', `Haciendo UPSERT a Qdrant con ID de punto: ${qdrantId}`);
        const response = await axios.put(apiUrl, qdrantPayload, { params: { wait: 'true' }, timeout: 20000 });
        if (response.data?.result?.status === 'completed') {
            log('INFO', 'Qdrant: UPSERT completado con éxito.');
        } else {
            log('WARN', 'Qdrant: UPSERT finalizado con estado inesperado.', { response: response.data });
        }
    } catch (error) {
        log('ERROR', 'Error en UPSERT a Qdrant.', {
            status: error.response?.status,
            data: error.response?.data,
            message: error.message
        });
    }
}


/**
 * Orquestador Principal
 */
async function main() {
    log('INFO', 'Obrero (JS) iniciado. Esperando JSON V7 desde stdin...');
    let inputData;

    try {
        const rawInput = await readStdin();
        if (!rawInput) {
            log('ERROR', 'La entrada (stdin) está vacía.');
            process.exit(1);
        }
        inputData = JSON.parse(rawInput);
        log('INFO', 'JSON V7 recibido y parseado correctamente.');
    } catch (e) {
        log('ERROR', 'La entrada no es un JSON válido.', { error: e.message });
        process.exit(1);
    }

    const structuralBody = inputData.structural_body;
    if (!structuralBody) {
        log('ERROR', "El JSON de entrada no contiene 'structural_body'.");
        process.exit(1);
    }

    const { anchor_uuid, payload } = structuralBody;
    if (!anchor_uuid || !payload) {
        log('ERROR', "'anchor_uuid' o 'payload' faltan en 'structural_body'.");
        process.exit(1);
    }

    // Inicializar cliente PocketBase SDK
    const pb = new PocketBase(POCKETBASE_URL);
    
    // Autenticar
    const isAuthenticated = await authenticatePocketBase(pb);
    if (!isAuthenticated) {
        log('FATAL', 'No se pudo autenticar con PocketBase. Abortando.');
        process.exit(1);
    }

    // Asegurar colección de PocketBase
    const collectionOk = await ensurePocketbaseCollection(pb);
    if (!collectionOk) {
        log('FATAL', `No se pudo asegurar la existencia de la colección '${POCKETBASE_COLLECTION}'. Abortando.`);
        process.exit(1);
    }

    // UPSERT en PocketBase
    const recordId = await upsertToPocketBase(pb, anchor_uuid, payload);
    if (recordId) {
        // Obtener vector
        const vector = await getVector(payload);
        if (vector) {
            // Asegurar colección de Qdrant y UPSERT
            const qdrantCollectionOk = await ensureQdrantCollection(vector.length);
            if(qdrantCollectionOk) {
                await upsertToQdrant(anchor_uuid, vector, payload);
            } else {
                 log('FATAL', `No se pudo asegurar la existencia de la colección '${QDRANT_COLLECTION}'. Abortando upsert a Qdrant.`);
            }
        }
    }

    log('INFO', 'Proceso del Obrero (JS) finalizado.');
}

main().catch(error => {
    log('FATAL', 'Error no capturado en el flujo principal.', { error: error.message, stack: error.stack });
    process.exit(1);
});
