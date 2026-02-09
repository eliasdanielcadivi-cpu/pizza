const PocketBase = require('pocketbase/cjs');
const fs = require('fs/promises');
const path = require('path');

// --- Configuration ---
const POCKETBASE_URL = 'http://127.0.0.1:8090';
const ADMIN_EMAIL = 'admin@pizzaproject.local';
const ADMIN_PASSWORD = 'SuperSecurePassword123!';

const LOG_DIR = path.resolve(__dirname, '../../logs/dev');
const GEMINI_MD_PATH = path.resolve(__dirname, '../../GEMINI.md');

const COLLECTIONS_SCHEMA_DEFINITIONS = {
    system_knowledge: {
        name: 'system_knowledge',
        type: 'base',
        fields: [
            { name: 'module', type: 'text', required: true, unique: false, options: { min: null, max: null, pattern: "" } },
            { name: 'topic', type: 'text', required: true, unique: false, options: { min: null, max: null, pattern: "" } },
            { name: 'raw_content', type: 'text', required: true, unique: false, options: { min: null, max: null, pattern: "" } },
            { name: 'verified', type: 'bool', required: false, unique: false, options: {} }
        ],
        indexes: [],
        listRule: "",
        viewRule: "",
        createRule: null,
        updateRule: null,
        deleteRule: null
    },
    dev_benchmarks: {
        name: 'dev_benchmarks',
        type: 'base',
        fields: [
            { name: 'test_name', type: 'text', required: true, unique: true, options: { min: null, max: null, pattern: "" } },
            { name: 'validation_rules', type: 'json', required: false, unique: false, options: {} },
            { name: 'last_success', type: 'date', required: false, unique: false, options: {} }
        ],
        indexes: [],
        listRule: "",
        viewRule: "",
        createRule: null,
        updateRule: null,
        deleteRule: null
    }
};

// --- Main Execution ---
async function main() {
    const client = new PocketBase(POCKETBASE_URL);

    try {
        console.log('Attempting to authenticate with PocketBase...');
        await client.admins.authWithPassword(ADMIN_EMAIL, ADMIN_PASSWORD);
        console.log('Authentication successful.');

        // 1. Create Collections using the refactored function
        await createSystemCollections(client);

        // 2. "Insightful Validation" (Anti-Hallucination Protocol)
        console.log('Initiating schema introspection and validation...');
        for (const key in COLLECTIONS_SCHEMA_DEFINITIONS) {
            const intendedSchema = COLLECTIONS_SCHEMA_DEFINITIONS[key];
            const liveCollection = await client.collections.getOne(intendedSchema.name);
            validateLiveSchemaAgainstIntended(intendedSchema, liveCollection);
            console.log(`Validation PASSED for collection '${intendedSchema.name}'. Live schema matches intended definition.`);
        }

        // 3. Success Protocol: Update GEMINI.md
        await updateGeminiMd();
        console.log('Misión Crítica: Suelo de Conocimiento configurado y validado. Protocolo de Rastro completado.');

    } catch (error) {
        // 4. Failure Protocol: Log Error
        console.error('CRITICAL FAILURE DETECTED:', error.message);
        if (error.cause) console.error('Caused by:', error.cause);
        await logErrorToFile(error);
        process.exit(1); // Exit with error code to indicate failure
    } finally {
        // Ensure client disconnects if necessary, though PocketBase client often manages connections internally.
        // If there's an explicit client.disconnect() or similar, it would go here.
    }
}

// --- Refactored Collection Creation Function ---
async function createSystemCollections(client) {
    console.log('Starting creation of system knowledge and dev benchmarks collections...');

    for (const key in COLLECTIONS_SCHEMA_DEFINITIONS) {
        const schemaDef = COLLECTIONS_SCHEMA_DEFINITIONS[key];
        try {
            const existingCollections = await client.collections.getFullList();
            const existing = existingCollections.find(c => c.name === schemaDef.name);

            if (existing) {
                console.log(`Collection '${schemaDef.name}' already exists. Skipping creation.`);
            } else {
                console.log(`Creating collection: '${schemaDef.name}'`);
                await client.collections.create(schemaDef);
                console.log(`Collection '${schemaDef.name}' created successfully.`);
            }
        } catch (error) {
            console.error(`❌ Error creating collection ${schemaDef.name}:`, error.message);
            throw new Error(`Failed to create collection '${schemaDef.name}': ${error.message}`, { cause: error });
        }
    }
    console.log('Collection creation process completed.');
}

// --- Helper Functions for Validation ---

/**
 * Validates the live PocketBase collection schema against the intended schema definition.
 * Throws an error if any discrepancies are found.
 * @param {object} intendedSchema The predefined schema object.
 * @param {object} liveCollection The live collection object fetched from PocketBase.
 */
function validateLiveSchemaAgainstIntended(intendedSchema, liveCollection) {
    if (!liveCollection.fields || !Array.isArray(liveCollection.fields)) {
        throw new Error(`Validation Error for collection '${intendedSchema.name}': Live fields definition is missing or malformed. Expected an array.`);
    }

    // Validate collection-level properties (name, type)
    if (liveCollection.name !== intendedSchema.name) {
        throw new Error(`Validation Error for collection '${intendedSchema.name}': Name mismatch. Expected '${intendedSchema.name}', got '${liveCollection.name}'.`);
    }
    if (liveCollection.type !== intendedSchema.type) {
        throw new Error(`Validation Error for collection '${intendedSchema.name}': Type mismatch. Expected '${intendedSchema.type}', got '${liveCollection.type}'.`);
    }

    // Validate field count
    const liveCustomFieldsCount = liveCollection.fields.filter(f => !f.system).length;

    if (intendedSchema.fields.length !== liveCustomFieldsCount) {
        throw new Error(`Validation Error for collection '${intendedSchema.name}': Field count mismatch. Expected ${intendedSchema.fields.length} custom fields, but found ${liveCustomFieldsCount} custom fields in DB.`);
    }

    // Validate each field
    for (const intendedField of intendedSchema.fields) {
        const liveField = liveCollection.fields.find(f => f.name === intendedField.name);

        if (!liveField) {
            throw new Error(`Validation Error for collection '${intendedField.name}': Field '${intendedField.name}' is missing in the live schema.`);
        }

        // Basic type and required check for fields
        if (liveField.type !== intendedField.type) {
            throw new Error(`Validation Error for collection '${intendedField.name}': Field '${intendedField.name}' type mismatch. Expected '${intendedField.type}', got '${liveField.type}'.`);
        }
        if (liveField.required !== intendedField.required) {
            throw new Error(`Validation Error for collection '${intendedField.name}': Field '${intendedField.name}' required status mismatch. Expected '${intendedField.required}', got '${liveField.required}'.`);
        }
        // Add more checks for other field properties (unique, options, etc.) as deemed critical.
    }
}

// --- Helper Functions for Logging ---

async function updateGeminiMd() {
    let content = await fs.readFile(GEMINI_MD_PATH, 'utf-8');

    const updateHeader = "\n## 5. ACTUALIZACIÓN DE INFRAESTRUCTURA (ARES-ALPHA)\n";
    const updateBody = `
- **Fecha:** ${new Date().toISOString()}
- **Acción:** Configuración del Suelo de Conocimiento.
- **Resultado:** Creación y validación de las siguientes colecciones en PocketBase:
    - 'system_knowledge' (module:text, topic:text, raw_content:text, verified:bool)
    - 'dev_benchmarks' (test_name:text, validation_rules:json, last_success:date)
- **Estado:** Estructuras validadas contra esquema. Protocolo anti-alucinación exitoso.
`;

    // Ensure the header exists and avoid duplicate entries for the same update.
    if (!content.includes(updateHeader)) {
        content += updateHeader;
    }

    // Simple check to avoid appending the same update repeatedly if the file was manually edited
    if (!content.includes("Suelo de Conocimiento configurado y validado")) {
        content += updateBody;
        await fs.writeFile(GEMINI_MD_PATH, content);
        console.log('GEMINI.md actualizado con los cambios de infraestructura.');
    } else {
        console.log('GEMINI.md ya contiene la entrada de configuración del Suelo de Conocimiento. Omitiendo actualización.');
    }
}

async function logErrorToFile(error) {
    const timestamp = new Date().toISOString().replace(/:/g, '-').replace(/\..+/, ''); // Remove milliseconds
    const logFileName = `ERROR_${timestamp}.log`;
    const logFilePath = path.join(LOG_DIR, logFileName);

    // Ensure the log directory exists
    try {
        await fs.mkdir(LOG_DIR, { recursive: true });
    } catch (mkdirErr) {
        console.error(`Failed to create log directory ${LOG_DIR}: ${mkdirErr.message}`);
        // Continue trying to write to file, might still succeed if partial path exists
    }

    const errorContent = `
TIMESTAMP: ${new Date().toISOString()}
ERROR: ${error.message}
STATUS: ${error.status || 'N/A'}
CODE: ${error.data ? error.data.code : 'N/A'}
MESSAGE: ${error.data ? JSON.stringify(error.data.message) : 'N/A'}
DATA: ${error.data ? JSON.stringify(error.data, null, 2) : 'N/A'}
STACK: ${error.stack}
CAUSE: ${error.cause ? (error.cause.stack || error.cause.message) : 'N/A'}
    `;

    try {
        await fs.writeFile(logFilePath, errorContent);
        console.error(`Detalles del error registrados en: ${logFilePath}`);
    } catch (writeErr) {
        console.error(`Failed to write error log to ${logFilePath}: ${writeErr.message}`);
    }
}

// Execute the main function
main();
