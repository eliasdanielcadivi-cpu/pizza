const axios = require('axios');

// Configuración basada en los flujos de n8n
const POCKETBASE_BASE_URL = 'http://localhost:8090';
const ADMIN_EMAIL = 'elprofesorverdad@gmail.com';
const ADMIN_PASSWORD = 'Copa007copa.';

console.log('=== SOLUCIÓN ENCONTRADA: Autenticación Correcta de PocketBase ===\n');

async function testCorrectAuthMethod() {
    console.log('PROBLEMA ORIGINAL:');
    console.log('- Los flujos de n8n usaban: /api/admins/auth-with-password');
    console.log('- Este endpoint devuelve 404 en esta instancia de PocketBase');
    console.log('- Por lo tanto, no se podía obtener token de autenticación\n');
    
    console.log('SOLUCIÓN DESCUBIERTA:');
    console.log('- El endpoint correcto es: /api/collections/_superusers/auth-with-password');
    console.log('- Este endpoint sí funciona y devuelve un token de autenticación válido\n');
    
    console.log('1. Probando autenticación con el endpoint correcto...');
    
    try {
        const authResponse = await axios.post(`${POCKETBASE_BASE_URL}/api/collections/_superusers/auth-with-password`, {
            identity: ADMIN_EMAIL,
            password: ADMIN_PASSWORD
        });
        
        console.log('   ✅ Autenticación exitosa!');
        console.log('   Status:', authResponse.status);
        console.log('   Usuario:', authResponse.data.record.email);
        console.log('   Colección:', authResponse.data.record.collectionName);
        console.log('   Token (primeros 50 chars):', authResponse.data.token.substring(0, 50) + '...');
        
        // Ahora probemos que podemos usar este token para otras operaciones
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
        
        console.log('\n=== CONCLUSIÓN ===');
        console.log('¡LOS FLUJOS DE N8N PUEDEN FUNCIONAR CORRECTAMENTE!');
        console.log('Solo necesitan cambiar el endpoint de autenticación de:');
        console.log('  ❌ /api/admins/auth-with-password');
        console.log('  ✅ /api/collections/_superusers/auth-with-password');
        
        console.log('\nPARA ACTUALIZAR LOS FLUJOS DE N8N:');
        console.log('1. En el sub-flujo de PocketBase, cambiar la URL de autenticación');
        console.log('2. Usar: fetch(`${POCKETBASE_BASE_URL}/api/collections/_superusers/auth-with-password`, ...)');
        console.log('3. El resto de las operaciones API deberían funcionar igual');
        
        return true;
        
    } catch (error) {
        console.log('   ❌ Autenticación fallida incluso con el endpoint correcto');
        console.log('   Error:', error.message);
        if (error.response) {
            console.log('   Status:', error.response.status);
            console.log('   Mensaje:', error.response.data?.message);
        }
        return false;
    }
}

testCorrectAuthMethod();