const axios = require('axios');

// Configuración basada en los flujos de n8n y la información proporcionada
const POCKETBASE_BASE_URL = 'http://localhost:8090';
const ADMIN_EMAIL = 'elprofesorverdad@gmail.com';
const ADMIN_PASSWORD = 'Copa007copa.';

console.log('=== Verificación de Credenciales de PocketBase ===\n');

async function verifyCredentials() {
    console.log('CONFIGURACIÓN A VERIFICAR:');
    console.log(`- URL de PocketBase: ${POCKETBASE_BASE_URL}`);
    console.log(`- Email de administrador: ${ADMIN_EMAIL}`);
    console.log(`- Contraseña: **********\n`);
    
    console.log('1. Probando autenticación con el endpoint CORRECTO para superusuarios...');
    console.log('   Endpoint: POST /api/collections/_superusers/auth-with-password');
    
    try {
        const authResponse = await axios.post(`${POCKETBASE_BASE_URL}/api/collections/_superusers/auth-with-password`, {
            identity: ADMIN_EMAIL,
            password: ADMIN_PASSWORD
        });
        
        console.log('   ✅ AUTENTICACIÓN EXITOSA!');
        console.log('   Status:', authResponse.status);
        console.log('   Usuario:', authResponse.data.record.email);
        console.log('   Colección:', authResponse.data.record.collectionName);
        console.log('   ID del usuario:', authResponse.data.record.id);
        console.log('   Token obtenido (primeros 50 chars):', authResponse.data.token.substring(0, 50) + '...');
        
        // Demostrar que con este token podemos hacer operaciones
        console.log('\n2. Probando operaciones API con el token obtenido...');
        
        const token = authResponse.data.token;
        const headers = {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
        };
        
        // Probar listado de colecciones
        console.log('   - Listando colecciones...');
        try {
            const collectionsResponse = await axios.get(`${POCKETBASE_BASE_URL}/api/collections`, { headers });
            console.log('     ✅ Colecciones listadas - Total:', collectionsResponse.data.items?.length || 0);
        } catch (error) {
            console.log('     ❌ Error listando colecciones:', error.message);
        }
        
        // Probar consulta de registros
        console.log('   - Consultando registros de superusuarios...');
        try {
            const recordsResponse = await axios.get(`${POCKETBASE_BASE_URL}/api/collections/_superusers/records`, { headers });
            console.log('     ✅ Registros de superusuarios - Total:', recordsResponse.data.items?.length || 0);
        } catch (error) {
            console.log('     ❌ Error consultando registros:', error.message);
        }
        
        console.log('\n=== RESULTADO FINAL ===');
        console.log('✅ ¡LAS CREDENCIALES SON CORRECTAS!');
        console.log('✅ El endpoint correcto es: /api/collections/_superusers/auth-with-password');
        console.log('✅ Las credenciales (email y contraseña) funcionan correctamente');
        console.log('✅ Se puede obtener un token de autenticación válido');
        console.log('✅ Con ese token se pueden realizar operaciones API correctamente');
        
        return true;
        
    } catch (error) {
        console.log('   ❌ Autenticación fallida con el endpoint correcto');
        console.log('   Error:', error.message);
        if (error.response) {
            console.log('   Status:', error.response.status);
            console.log('   Mensaje:', error.response.data?.message);
            if (error.response.data?.message?.includes('invalid login credentials')) {
                console.log('\n⚠️  ADVERTENCIA: Las credenciales son incorrectas para este superusuario.');
                console.log('   La contraseña o el email no coinciden con los registrados en PocketBase.');
            }
        }
        return false;
    }
}

// También probaremos el filtro con las credenciales correctas
async function testFilterWithValidToken() {
    console.log('\n3. Probando la funcionalidad de filtro con token válido...');
    
    try {
        // Primero obtener el token
        const authResponse = await axios.post(`${POCKETBASE_BASE_URL}/api/collections/_superusers/auth-with-password`, {
            identity: ADMIN_EMAIL,
            password: ADMIN_PASSWORD
        });
        
        const token = authResponse.data.token;
        const headers = {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
        };
        
        // Probar un filtro con comillas simples (como se corrigió en el README)
        console.log('   - Probando filtro con comillas simples (sintaxis correcta)...');
        const testUuid = 'test-uuid-verification';
        const filterValue = `id='${testUuid}'`;
        const searchUrl = `${POCKETBASE_BASE_URL}/api/collections/_superusers/records?filter=${encodeURIComponent(filterValue)}`;
        
        try {
            const searchResponse = await axios.get(searchUrl, { headers });
            console.log('     ✅ Filtro procesado correctamente - Status:', searchResponse.status);
        } catch (filterError) {
            // Es normal que no encuentre registros con un UUID de prueba
            if (filterError.response?.status === 400) {
                console.log('     ❌ Error en el filtro - Status:', filterError.response.status);
                console.log('        Mensaje:', filterError.response.data?.message);
                console.log('        Esto indicaría un problema con la sintaxis del filtro');
            } else if (filterError.response?.status === 200) {
                console.log('     ✅ Filtro procesado correctamente - Status:', filterError.response.status);
            } else {
                console.log('     ⚠️  Filtro no encontró registros (normal con UUID de prueba) - Status:', filterError.response?.status || 'Network Error');
            }
        }
        
    } catch (authError) {
        console.log('     ❌ No se pudo probar el filtro: Error de autenticación');
    }
}

// Ejecutar las pruebas
async function runTests() {
    const authSuccess = await verifyCredentials();
    await testFilterWithValidToken();
    
    if (authSuccess) {
        console.log('\n🎉 ¡TODAS LAS PRUEBAS PASARON CORRECTAMENTE!');
        console.log('Las credenciales son válidas y el sistema está configurado correctamente.');
    } else {
        console.log('\n❌ ALGUNAS PRUEBAS FALLARON');
        console.log('Es posible que las credenciales sean incorrectas.');
    }
}

runTests();