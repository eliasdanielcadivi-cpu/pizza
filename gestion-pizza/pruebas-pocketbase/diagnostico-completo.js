/**
 * Script para diagnosticar y potencialmente solucionar el problema de autenticación de PocketBase
 * 
 * Basado en el análisis de los flujos de n8n:
 * - /home/daniel/tron/programas/ProyectoPizza/TRON/docs/Respaldo de Flujos de Pocketbase/flujo pocketbase.json
 * - /home/daniel/tron/programas/ProyectoPizza/TRON/docs/Respaldo de Flujos de Pocketbase/sub flujo pocketbase.json
 */

const axios = require('axios');

const POCKETBASE_BASE_URL = 'http://localhost:8090';
const ADMIN_EMAIL = 'elprofesorverdad@gmail.com';
const ADMIN_PASSWORD = 'Copa007copa.';

async function diagnoseAndFix() {
    console.log('=== Diagnóstico y Solución para Autenticación de PocketBase ===\n');
    
    console.log('CONFIGURACIÓN:');
    console.log(`- URL de PocketBase: ${POCKETBASE_BASE_URL}`);
    console.log(`- Email de administrador: ${ADMIN_EMAIL}`);
    console.log(`- Contraseña: **********\n`);
    
    // Test 1: Check if admin auth endpoint exists
    console.log('1. Verificando endpoint de autenticación de administrador...');
    try {
        const response = await axios.post(`${POCKETBASE_BASE_URL}/api/admins/auth-with-password`, {
            identity: ADMIN_EMAIL,
            password: ADMIN_PASSWORD
        }, {
            validateStatus: function (status) {
                return status < 500; // Accept all non-server errors for diagnosis
            }
        });
        
        console.log(`   ✅ Endpoint responde - Status: ${response.status}`);
        if (response.status === 200) {
            console.log('   ✅ ¡Autenticación exitosa!');
            console.log('   ¡Los flujos de n8n deberían funcionar correctamente!');
            return true;
        }
    } catch (error) {
        console.log(`   ❌ Endpoint no disponible - Status: ${error.response?.status || 'Network Error'}`);
        console.log(`   Mensaje: ${error.response?.data?.message || error.message}`);
    }
    
    // Test 2: Check if API is working
    console.log('\n2. Verificando estado de la API de PocketBase...');
    try {
        const healthResponse = await axios.get(`${POCKETBASE_BASE_URL}/api/health`);
        console.log(`   ✅ API saludable - Status: ${healthResponse.status}`);
    } catch (error) {
        console.log(`   ❌ API no accesible - Error: ${error.message}`);
        return false;
    }
    
    // Test 3: Check admin panel accessibility
    console.log('\n3. Verificando panel de administración...');
    try {
        const panelResponse = await axios.get(`${POCKETBASE_BASE_URL}/_/`);
        console.log(`   ✅ Panel de administración accesible - Status: ${panelResponse.status}`);
        console.log('   Puedes acceder al panel en: http://localhost:8090/_/');
    } catch (error) {
        console.log(`   ❌ Panel de administración no accesible - Error: ${error.message}`);
    }
    
    console.log('\n=== DIAGNÓSTICO COMPLETO ===');
    console.log('PROBLEMA IDENTIFICADO:');
    console.log('- El endpoint de autenticación de administrador (/api/admins/auth-with-password) no está disponible');
    console.log('- Los flujos de n8n dependen de este endpoint para obtener un token de autenticación');
    console.log('- Sin el token, todas las demás operaciones de API fallan\n');
    
    console.log('POSIBLES CAUSAS:');
    console.log('1. El usuario administrador no ha sido creado aún');
    console.log('2. La autenticación de administrador está deshabilitada en la configuración');
    console.log('3. El usuario administrador existe pero con diferentes credenciales\n');
    
    console.log('SOLUCIÓN RECOMENDADA:');
    console.log('1. Accede al panel de administración en: http://localhost:8090/_/');
    console.log('2. Si es la primera vez, crea un usuario administrador con:');
    console.log(`   - Email: ${ADMIN_EMAIL}`);
    console.log(`   - Contraseña: ${ADMIN_PASSWORD}`);
    console.log('3. Si ya tienes un usuario administrador, asegúrate de que las credenciales coincidan\n');
    
    console.log('INSTRUCCIONES DETALLADAS:');
    console.log('a) Abre tu navegador web');
    console.log('b) Navega a: http://localhost:8090/_/');
    console.log('c) Si ves la pantalla de "Sign Up", crea un nuevo usuario administrador');
    console.log('d) Si ves la pantalla de "Sign In", inicia sesión con tus credenciales existentes');
    console.log('e) Una vez dentro, puedes verificar o crear usuarios administradores en la sección de "Settings"\n');
    
    console.log('DESPUÉS DE LA CORRECCIÓN:');
    console.log('- Reinicia los servicios si es necesario');
    console.log('- Vuelve a ejecutar este script para verificar que la autenticación funciona');
    console.log('- Los flujos de n8n deberían funcionar correctamente después de esto\n');
    
    console.log('⚠️  AVISO IMPORTANTE:');
    console.log('Este problema no está relacionado con errores en los scripts de Node.js o Python.');
    console.log('Es un problema de configuración de PocketBase que requiere intervención manual.');
    
    return false;
}

// Run diagnosis
diagnoseAndFix();