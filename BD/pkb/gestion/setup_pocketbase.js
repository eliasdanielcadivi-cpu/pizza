const PocketBase = require('pocketbase/cjs');
const PB_URL = process.env.POCKETBASE_URL || 'http://127.0.0.1:8090';
const ADMIN_EMAIL = process.env.ADMIN_EMAIL || 'admin@pizzaproject.local';
const ADMIN_PASSWORD = process.env.ADMIN_PASSWORD || 'SuperSecurePassword123!';

const KNOWLEDGE_COLLECTION = 'system_knowledge';

// Definición del esquema para la colección 'system_knowledge'
const knowledgeSchema = {
    "name": KNOWLEDGE_COLLECTION,
    "type": "base",
    "fields": [
        {
            "name": "raw_content",
            "type": "text",
            "required": true,
            "options": {
                "min": 10
            }
        },
        {
            "name": "source",
            "type": "text",
            "required": false
        }
    ],
    "listRule": null,
    "viewRule": null,
    "createRule": null,
    "updateRule": null,
    "deleteRule": null,
};

// Contenido de prueba para insertar si la colección está vacía
const testContent = {
    "raw_content": "La Pizzería de Daniel en el Proyecto Pizza es famosa por su Pizza Margarita, que contiene Queso Mozzarella fresco y albahaca. Este establecimiento es un pilar fundamental de la arquitectura de microservicios, demostrando la integración de Cognee, Qdrant, y Redis para una memoria cognitiva avanzada.",
    "source": "internal_test_data"
};


async function main() {
    console.log(`--- Iniciando Configuración de PocketBase en ${PB_URL} ---`);
    const pb = new PocketBase(PB_URL);

    // 1. Autenticar como Admin
    try {
        console.log(`1. Autenticando como admin (${ADMIN_EMAIL})...`);
        await pb.admins.authWithPassword(ADMIN_EMAIL, ADMIN_PASSWORD);
        console.log("   ✅ Autenticación exitosa.");
    } catch (error) {
        console.error("   ❌ ERROR: La autenticación del administrador falló. Verifique las credenciales y que la instancia de PocketBase esté en ejecución.", error.message);
        if (error.originalError) console.error("      Detalles:", error.originalError.data);
        return;
    }

    // 2. Asegurar que la colección 'system_knowledge' exista
    let collection;
    try {
        console.log(`2. Verificando la existencia de la colección '${KNOWLEDGE_COLLECTION}'...`);
        collection = await pb.collections.getOne(KNOWLEDGE_COLLECTION);
        console.log(`   ✅ La colección '${KNOWLEDGE_COLLECTION}' ya existe.`);
    } catch (error) {
        if (error.status === 404) {
            console.log("   - La colección no existe. Creándola...");
            try {
                collection = await pb.collections.create(knowledgeSchema);
                console.log(`   ✅ Colección '${KNOWLEDGE_COLLECTION}' creada exitosamente.`);
            } catch (createError) {
                console.error(`   ❌ ERROR: No se pudo crear la colección '${KNOWLEDGE_COLLECTION}'.`, createError.message);
                if (createError.originalError) console.error("      Detalles:", createError.originalError.data);
                return;
            }
        } else {
            console.error(`   ❌ ERROR: Ocurrió un error al verificar la colección.`, error.message);
            if (error.originalError) console.error("      Detalles:", error.originalError.data);
            return;
        }
    }

    // 3. Verificar si la colección tiene datos y poblarla si es necesario
    try {
        console.log(`3. Verificando si la colección '${KNOWLEDGE_COLLECTION}' tiene registros...`);
        const records = await pb.collection(KNOWLEDGE_COLLECTION).getList(1, 1);
        if (records.totalItems === 0) {
            console.log("   - La colección está vacía. Insertando un registro de prueba...");
            const newRecord = await pb.collection(KNOWLEDGE_COLLECTION).create(testContent);
            console.log(`   ✅ Registro de prueba insertado con éxito (ID: ${newRecord.id}).`);
        } else {
            console.log(`   ✅ La colección ya contiene ${records.totalItems} registro(s). No se necesita acción.`);
        }
    } catch (error) {
        console.error("   ❌ ERROR: Ocurrió un error al verificar o poblar la colección.", error.message);
        if (error.originalError) console.error("      Detalles:", error.originalError.data);
        return;
    }

    console.log("\n--- Configuración de PocketBase Finalizada ---");
}

main().catch(err => {
    console.error("Error inesperado durante la ejecución del script:", err);
});
