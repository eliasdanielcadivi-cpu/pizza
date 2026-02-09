const PocketBase = require('pocketbase/cjs');
const PB_URL = process.env.POCKETBASE_URL || 'http://127.0.0.1:8090';
const ADMIN_EMAIL = process.env.ADMIN_EMAIL || 'admin@pizzaproject.local';
const ADMIN_PASSWORD = process.env.ADMIN_PASSWORD || 'SuperSecurePassword123!';

const COLLECTIONS_TO_DELETE = ['system_knowledge']; // Añade otras colecciones si es necesario

async function main() {
    console.log(`--- Iniciando Limpieza de Colecciones en PocketBase: ${PB_URL} ---`);
    const pb = new PocketBase(PB_URL);

    // 1. Autenticar como Admin
    try {
        console.log(`Autenticando como admin (${ADMIN_EMAIL})...`);
        await pb.admins.authWithPassword(ADMIN_EMAIL, ADMIN_PASSWORD);
        console.log("   ✅ Autenticación exitosa.");
    } catch (error) {
        console.error("   ❌ ERROR: La autenticación del administrador falló.", error.message);
        return;
    }

    // 2. Eliminar colecciones
    for (const collectionName of COLLECTIONS_TO_DELETE) {
        try {
            console.log(`- Intentando eliminar la colección '${collectionName}'...`);
            await pb.collections.delete(collectionName);
            console.log(`  ✅ Colección '${collectionName}' eliminada exitosamente.`);
        } catch (error) {
            if (error.status === 404) {
                console.log(`  - La colección '${collectionName}' no existía. No se necesita acción.`);
            } else {
                console.error(`  ❌ ERROR al eliminar la colección '${collectionName}'.`, error.message);
            }
        }
    }

    console.log("\n--- Limpieza de Colecciones Finalizada ---");
}

main().catch(err => {
    console.error("Error inesperado durante la ejecución del script de limpieza:", err);
});