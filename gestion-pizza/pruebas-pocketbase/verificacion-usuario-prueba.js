const axios = require('axios');

// Configuración con el superusuario de prueba
const POCKETBASE_BASE_URL = 'http://localhost:8090';
const TEST_EMAIL = 'test@admin.com';
const TEST_PASSWORD = 'TestPass123!';

console.log('=== Verificación con Superusuario de Prueba ===\n');

async function verifyTestUser() {
    console.log('CONFIGURACIÓN A VERIFICAR:');
    console.log(`- URL de PocketBase: ${POCKETBASE_BASE_URL}`);
    console.log(`- Email de prueba: ${TEST_EMAIL}`);
    console.log(`- Contraseña de prueba: **********\n`);
    
    console.log('1. Probando autenticación con el superusuario de prueba...');
    console.log('   Endpoint: POST /api/collections/_superusers/auth-with-password');
    
    try {
        const authResponse = await axios.post(`${POCKETBASE_BASE_URL}/api/collections/_superusers/auth-with-password`, {
            identity: TEST_EMAIL,
            password: TEST_PASSWORD
        });
        
        console.log('   ✅ AUTENTICACIÓN EXITOSA CON SUPERUSUARIO DE PRUEBA!');
        console.log('   Status:', authResponse.status);
        console.log('   Usuario:', authResponse.data.record.email);
        console.log('   Colección:', authResponse.data.record.collectionName);
        console.log('   ID del usuario:', authResponse.data.record.id);
        console.log('   Token obtenido (primeros 50 chars):', authResponse.data.token.substring(0, 50) + '...');
        
        console.log('\n=== CONCLUSIÓN ===');
        console.log('✅ El endpoint de autenticación de superusuarios funciona correctamente');
        console.log('✅ El problema está específicamente con el usuario elprofesorverdad@gmail.com');
        console.log('✅ Las credenciales originales pueden haber sido modificadas o eliminadas');
        
        return true;
        
    } catch (error) {
        console.log('   ❌ Autenticación fallida con el superusuario de prueba');
        console.log('   Error:', error.message);
        if (error.response) {
            console.log('   Status:', error.response.status);
            console.log('   Mensaje:', error.response.data?.message);
        }
        return false;
    }
}

// Ejecutar la prueba
verifyTestUser();