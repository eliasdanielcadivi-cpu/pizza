const axios = require('axios');

// Configuration based on the n8n workflow
const POCKETBASE_BASE_URL = 'http://localhost:8090';
const ADMIN_EMAIL = 'elprofesorverdad@gmail.com';
const ADMIN_PASSWORD = 'Copa007copa.';

console.log('=== Prueba de Endpoints de PocketBase usados por n8n ===\n');

async function testEndpoints() {
    // Test 1: Admin authentication (this is what n8n tries to do first)
    console.log('1. Probando autenticación de administrador...');
    console.log('   Endpoint: POST /api/admins/auth-with-password');
    
    try {
        const authResponse = await axios.post(`${POCKETBASE_BASE_URL}/api/admins/auth-with-password`, {
            identity: ADMIN_EMAIL,
            password: ADMIN_PASSWORD
        });
        console.log('   ✅ Autenticación exitosa - Status:', authResponse.status);
        const token = authResponse.data.token;
        console.log('   Token obtenido (primeros 30 chars):', token.substring(0, 30) + '...');
        
        // If auth succeeds, test other endpoints with the token
        await testOtherEndpoints(token);
        
    } catch (error) {
        console.log('   ❌ Autenticación fallida - Status:', error.response?.status || 'Network Error');
        console.log('   Mensaje:', error.response?.data?.message || error.message);
        
        if (error.response?.status === 404) {
            console.log('\n   *** DIAGNÓSTICO ***');
            console.log('   El endpoint de autenticación de administrador no está disponible.');
            console.log('   Este es el motivo exacto por el cual los flujos de n8n fallan.');
            console.log('   Todos los demás endpoints requerirán este token para funcionar.');
        }
        
        // Still test other endpoints to see if they exist
        await testOtherEndpoints(null);
    }
}

async function testOtherEndpoints(token) {
    console.log('\n2. Probando otros endpoints usados por n8n...\n');
    
    const headers = token ? { 'Authorization': `Admin ${token}` } : {};
    
    // Test 2: List collections with schema (used by n8n)
    console.log('2.1. Probando listado de colecciones con esquema...');
    console.log('    Endpoint: GET /api/collections?perPage=500&schema=1');
    
    try {
        const response = await axios.get(`${POCKETBASE_BASE_URL}/api/collections?perPage=500&schema=1`, {
            headers: { ...headers, 'Content-Type': 'application/json' },
            validateStatus: function (status) {
                return status < 500; // Accept all non-server errors
            }
        });
        console.log('    ✅ Respuesta - Status:', response.status);
        if (response.data?.items) {
            console.log('    Colecciones encontradas:', response.data.items.length);
        }
    } catch (error) {
        console.log('    ❌ Error - Status:', error.response?.status || 'Network Error');
        console.log('    Mensaje:', error.response?.data?.message || error.message);
    }
    
    // Test 3: Query records (used by n8n)
    console.log('\n2.2. Probando consulta de registros...');
    console.log('    Endpoint: GET /api/collections/test_collection/records');
    
    try {
        const response = await axios.get(`${POCKETBASE_BASE_URL}/api/collections/test_collection/records`, {
            headers: { ...headers, 'Content-Type': 'application/json' },
            validateStatus: function (status) {
                return status < 500; // Accept all non-server errors
            }
        });
        console.log('    ✅ Respuesta - Status:', response.status);
        if (response.data?.items) {
            console.log('    Registros encontrados:', response.data.items.length);
        }
    } catch (error) {
        console.log('    ❌ Error - Status:', error.response?.status || 'Network Error');
        console.log('    Mensaje:', error.response?.data?.message || error.message);
    }
    
    // Test 4: Create a record (used by n8n)
    console.log('\n2.3. Probando creación de registro...');
    console.log('    Endpoint: POST /api/collections/test_collection/records');
    
    try {
        const response = await axios.post(`${POCKETBASE_BASE_URL}/api/collections/test_collection/records`, {}, {
            headers: { ...headers, 'Content-Type': 'application/json' },
            validateStatus: function (status) {
                return status < 500; // Accept all non-server errors
            }
        });
        console.log('    ✅ Respuesta - Status:', response.status);
    } catch (error) {
        console.log('    ❌ Error - Status:', error.response?.status || 'Network Error');
        console.log('    Mensaje:', error.response?.data?.message || error.message);
    }
    
    // Test 5: Update a record (used by n8n)
    console.log('\n2.4. Probando actualización de registro...');
    console.log('    Endpoint: PATCH /api/collections/test_collection/records/test_id');
    
    try {
        const response = await axios.patch(`${POCKETBASE_BASE_URL}/api/collections/test_collection/records/test_id`, {}, {
            headers: { ...headers, 'Content-Type': 'application/json' },
            validateStatus: function (status) {
                return status < 500; // Accept all non-server errors
            }
        });
        console.log('    ✅ Respuesta - Status:', response.status);
    } catch (error) {
        console.log('    ❌ Error - Status:', error.response?.status || 'Network Error');
        console.log('    Mensaje:', error.response?.data?.message || error.message);
    }
    
    // Test 6: Delete a record (used by n8n)
    console.log('\n2.5. Probando eliminación de registro...');
    console.log('    Endpoint: DELETE /api/collections/test_collection/records/test_id');
    
    try {
        const response = await axios.delete(`${POCKETBASE_BASE_URL}/api/collections/test_collection/records/test_id`, {
            headers: { ...headers, 'Content-Type': 'application/json' },
            validateStatus: function (status) {
                return status < 500; // Accept all non-server errors
            }
        });
        console.log('    ✅ Respuesta - Status:', response.status);
    } catch (error) {
        console.log('    ❌ Error - Status:', error.response?.status || 'Network Error');
        console.log('    Mensaje:', error.response?.data?.message || error.message);
    }
    
    console.log('\n=== RESUMEN ===');
    console.log('Los endpoints de PocketBase existen y responden, pero:');
    if (!token) {
        console.log('- No se pudo obtener token de autenticación de administrador');
        console.log('- Por lo tanto, todas las operaciones que requieren autenticación fallarán');
        console.log('- Esta es la causa exacta del fallo en los flujos de n8n');
    } else {
        console.log('- Se obtuvo token de autenticación de administrador');
        console.log('- Todas las operaciones de API deberían funcionar correctamente');
    }
}

// Run the tests
testEndpoints();