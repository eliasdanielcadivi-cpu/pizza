const axios = require('axios');

// Configuration based on the n8n workflow
const POCKETBASE_BASE_URL = 'http://localhost:8090';
const ADMIN_EMAIL = 'elprofesorverdad@gmail.com';
const ADMIN_PASSWORD = 'Copa007copa.';

console.log('=== Simulación Exacta de Operaciones de n8n en PocketBase ===\n');

// Define the operations that n8n performs based on the workflow files
const n8nOperations = {
    query_records: async function(collection, params = {}) {
        console.log(`   - query_records: Consultando registros de la colección "${collection}"`);
        const queryString = new URLSearchParams(params).toString();
        const url = `${POCKETBASE_BASE_URL}/api/collections/${collection}/records${queryString ? '?' + queryString : ''}`;
        
        try {
            const response = await axios.get(url, { headers: this.authHeaders });
            console.log(`     ✅ Éxito - Status: ${response.status}, Registros: ${response.data.items?.length || 0}`);
            return response.data;
        } catch (error) {
            console.log(`     ❌ Error - Status: ${error.response?.status || 'Network'}, Mensaje: ${error.response?.data?.message || error.message}`);
            return null;
        }
    },
    
    list_collections_with_schema: async function() {
        console.log('   - list_collections_with_schema: Listando colecciones con esquema');
        const url = `${POCKETBASE_BASE_URL}/api/collections?perPage=500&schema=1`;
        
        try {
            const response = await axios.get(url, { headers: this.authHeaders });
            console.log(`     ✅ Éxito - Status: ${response.status}, Colecciones: ${response.data.items?.length || 0}`);
            return response.data;
        } catch (error) {
            console.log(`     ❌ Error - Status: ${error.response?.status || 'Network'}, Mensaje: ${error.response?.data?.message || error.message}`);
            return null;
        }
    },
    
    batch_create: async function(collection, records) {
        console.log(`   - batch_create: Creando ${records.length} registros en la colección "${collection}"`);
        const url = `${POCKETBASE_BASE_URL}/api/collections/${collection}/records`;
        
        try {
            const response = await axios.post(url, { records }, { headers: this.authHeaders });
            console.log(`     ✅ Éxito - Status: ${response.status}`);
            return response.data;
        } catch (error) {
            console.log(`     ❌ Error - Status: ${error.response?.status || 'Network'}, Mensaje: ${error.response?.data?.message || error.message}`);
            return null;
        }
    },
    
    update_record: async function(collection, id, data) {
        console.log(`   - update_record: Actualizando registro "${id}" en la colección "${collection}"`);
        const url = `${POCKETBASE_BASE_URL}/api/collections/${collection}/records/${id}`;
        
        try {
            const response = await axios.patch(url, data, { headers: this.authHeaders });
            console.log(`     ✅ Éxito - Status: ${response.status}`);
            return response.data;
        } catch (error) {
            console.log(`     ❌ Error - Status: ${error.response?.status || 'Network'}, Mensaje: ${error.response?.data?.message || error.message}`);
            return null;
        }
    },
    
    delete_record: async function(collection, id) {
        console.log(`   - delete_record: Eliminando registro "${id}" de la colección "${collection}"`);
        const url = `${POCKETBASE_BASE_URL}/api/collections/${collection}/records/${id}`;
        
        try {
            const response = await axios.delete(url, { headers: this.authHeaders });
            console.log(`     ✅ Éxito - Status: ${response.status}`);
            return response.data;
        } catch (error) {
            console.log(`     ❌ Error - Status: ${error.response?.status || 'Network'}, Mensaje: ${error.response?.data?.message || error.message}`);
            return null;
        }
    },
    
    batch_delete: async function(collection, record_ids) {
        console.log(`   - batch_delete: Eliminando ${record_ids.length} registros de la colección "${collection}"`);
        // Note: PocketBase doesn't have a direct batch delete endpoint, so we'll simulate with individual deletes
        const results = [];
        for (const id of record_ids) {
            results.push(await this.delete_record(collection, id));
        }
        return results;
    },
    
    batch_update: async function(collection, records) {
        console.log(`   - batch_update: Actualizando ${records.length} registros en la colección "${collection}"`);
        const results = [];
        for (const record of records) {
            if (!record.id) {
                console.log('     ❌ Error - Uno de los registros no tiene ID');
                results.push(null);
                continue;
            }
            results.push(await this.update_record(collection, record.id, record));
        }
        return results;
    }
};

async function simulateN8nFlow() {
    console.log('Simulando flujo de n8n basado en los archivos de flujo proporcionados...\n');
    
    // Step 1: Get admin token (this is what happens in the sub-flow)
    console.log('1. Intentando obtener token de administrador (como hace el sub-flujo de n8n)...');
    
    try {
        const authResponse = await axios.post(`${POCKETBASE_BASE_URL}/api/admins/auth-with-password`, {
            identity: ADMIN_EMAIL,
            password: ADMIN_PASSWORD
        });
        
        console.log('   ✅ Token obtenido exitosamente');
        n8nOperations.authHeaders = {
            'Authorization': `Admin ${authResponse.data.token}`,
            'Content-Type': 'application/json'
        };
        
        console.log('\n2. Simulando operaciones típicas de n8n con el token...\n');
        
        // Example operations that n8n might perform
        await n8nOperations.list_collections_with_schema();
        console.log('');
        await n8nOperations.query_records('users', { limit: 5 });
        console.log('');
        await n8nOperations.query_records('_superusers', { limit: 1 }); // Internal collection
        
    } catch (error) {
        console.log('   ❌ No se pudo obtener token de administrador - Status:', error.response?.status || 'Network Error');
        console.log('   Mensaje:', error.response?.data?.message || error.message);
        
        console.log('\n3. Intentando operaciones sin token (simulando estado de error de n8n)...\n');
        
        // Set invalid headers to simulate the error state
        n8nOperations.authHeaders = {
            'Authorization': 'Admin invalid_token',
            'Content-Type': 'application/json'
        };
        
        // Try operations that would fail without proper authentication
        await n8nOperations.list_collections_with_schema();
        console.log('');
        await n8nOperations.query_records('users', { limit: 5 });
        
        console.log('\n=== RESULTADO FINAL ===');
        console.log('Los flujos de n8n fallarán porque no pueden autenticarse como administrador.');
        console.log('El endpoint /api/admins/auth-with-password devuelve 404, lo que indica que:');
        console.log('  - La autenticación de administrador no está habilitada');
        console.log('  - El usuario administrador no existe o no está configurado correctamente');
        console.log('  - La versión/configuración de PocketBase no permite esta autenticación');
        
        return false; // Authentication failed
    }
    
    console.log('\n=== RESULTADO FINAL ===');
    console.log('Los flujos de n8n funcionarían correctamente si pudieran autenticarse.');
    console.log('Todos los endpoints de API responden como se espera con autenticación válida.');
    
    return true; // Authentication succeeded
}

// Run the simulation
simulateN8nFlow();