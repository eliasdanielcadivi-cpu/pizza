const axios = require('axios');

// Configuración basada en los flujos de n8n
const POCKETBASE_BASE_URL = 'http://localhost:8090';
const ADMIN_EMAIL = 'elprofesorverdad@gmail.com';
const ADMIN_PASSWORD = 'Copa007copa.';

console.log('=== Prueba de Métodos de Autenticación de PocketBase ===\n');

async function testAllAuthMethods() {
    console.log('1. Probando autenticación de administrador (método original)...');
    console.log('   Endpoint: POST /api/admins/auth-with-password');
    
    try {
        const response = await axios.post(`${POCKETBASE_BASE_URL}/api/admins/auth-with-password`, {
            identity: ADMIN_EMAIL,
            password: ADMIN_PASSWORD
        });
        console.log('   ✅ Autenticación de administrador exitosa!');
        console.log('   Token:', response.data.token.substring(0, 30) + '...');
    } catch (error) {
        console.log('   ❌ Autenticación de administrador fallida - Status:', error.response?.status);
        console.log('   Mensaje:', error.response?.data?.message || error.message);
    }
    
    console.log('\n2. Probando autenticación como usuario en una colección específica...');
    console.log('   Endpoint: POST /api/collections/users/auth-with-password');
    
    try {
        const response = await axios.post(`${POCKETBASE_BASE_URL}/api/collections/users/auth-with-password`, {
            identity: ADMIN_EMAIL,
            password: ADMIN_PASSWORD
        });
        console.log('   ✅ Autenticación de usuario exitosa!');
        console.log('   Token:', response.data.token.substring(0, 30) + '...');
    } catch (error) {
        console.log('   ❌ Autenticación de usuario fallida - Status:', error.response?.status);
        console.log('   Mensaje:', error.response?.data?.message || error.message);
    }
    
    console.log('\n3. Probando si existe una colección de usuarios...');
    console.log('   Endpoint: GET /api/collections/users');
    
    try {
        const response = await axios.get(`${POCKETBASE_BASE_URL}/api/collections/users`, {
            validateStatus: function (status) {
                return status < 500; // Aceptar todos los códigos de estado para diagnóstico
            }
        });
        console.log('   ✅ Colección de usuarios existe - Status:', response.status);
    } catch (error) {
        console.log('   ❌ Colección de usuarios no encontrada - Status:', error.response?.status);
    }
    
    console.log('\n4. Probando si existen otras colecciones posibles...');
    
    // Intentar obtener colecciones sin autenticación para ver qué hay
    try {
        const response = await axios.get(`${POCKETBASE_BASE_URL}/api/collections`, {
            validateStatus: function (status) {
                // Aceptar 401 también ya que requiere autenticación
                return status === 200 || status === 401 || status === 404;
            }
        });
        if (response.status === 200) {
            console.log('   ✅ Colecciones disponibles:', response.data.items?.length || 0);
            if (response.data.items && response.data.items.length > 0) {
                console.log('   Nombres de colecciones:', response.data.items.map(c => c.name).join(', '));
            }
        } else if (response.status === 401) {
            console.log('   ⚠️  Colecciones existen pero requieren autenticación (normal)');
        } else {
            console.log('   ❌ No se pudieron listar colecciones - Status:', response.status);
        }
    } catch (error) {
        console.log('   ❌ Error al intentar listar colecciones:', error.message);
    }
    
    console.log('\n5. Probando posibles endpoints alternativos de autenticación...');
    
    // Probar otros endpoints que podrían existir
    const possibleAuthEndpoints = [
        '/api/collections/_superusers/auth-with-password',
        '/api/collections/admins/auth-with-password',
        '/api/collections/auth/auth-with-password',
        '/api/accounts/auth-with-password'
    ];
    
    for (const endpoint of possibleAuthEndpoints) {
        try {
            const response = await axios.post(`${POCKETBASE_BASE_URL}${endpoint}`, {
                identity: ADMIN_EMAIL,
                password: ADMIN_PASSWORD
            }, {
                validateStatus: function (status) {
                    return status < 500;
                }
            });
            console.log(`   ✅ ${endpoint} - Status: ${response.status}`);
        } catch (error) {
            console.log(`   ❌ ${endpoint} - Status: ${error.response?.status || 'Network Error'}`);
        }
    }
    
    console.log('\n=== CONCLUSIONES ===');
    console.log('Si la autenticación de administrador (/api/admins/auth-with-password) sigue fallando con 404,');
    console.log('entonces el problema es que el endpoint no está disponible en esta instancia de PocketBase.');
    console.log('Esto puede suceder por configuraciones específicas del servidor o versiones de PocketBase.');
}

testAllAuthMethods();