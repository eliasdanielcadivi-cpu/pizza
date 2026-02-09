console.log('=== Instrucciones para Restablecer la Contraseña de Superusuario ===\n');

console.log('Según el análisis de la IA, las credenciales actuales son incorrectas.');
console.log('Para solucionar esto, debes restablecer la contraseña del superusuario.\n');

console.log('PASOS A SEGUIR:\n');

console.log('1. Ejecuta este comando en tu terminal para restablecer la contraseña:');
console.log('   docker exec pizza_pocketbase pocketbase superuser upsert elprofesorverdad@gmail.com \'NuevaContraseña123\'');
console.log('   (Reemplaza \'NuevaContraseña123\' con una contraseña segura de tu elección)\n');

console.log('2. Una vez que hayas cambiado la contraseña, actualiza el archivo docker-compose.yml:');
console.log('   En la sección del servicio obrero, cambia la variable de entorno:');
console.log('   POCKETBASE_ADMIN_PASSWORD=NuevaContraseña123');
console.log('   (Usa la misma contraseña que estableciste en el paso 1)\n');

console.log('3. También necesitarás actualizar cualquier otro lugar donde se use esta contraseña,\n   como en scripts de Node.js o Python.\n');

console.log('4. Reinicia los servicios después de hacer los cambios:');
console.log('   docker-compose down && docker-compose up -d\n');

console.log('5. Luego de completar estos pasos, vuelve a ejecutar los scripts de verificación.\n');

console.log('NOTA: La contraseña debe tener al menos 8 caracteres para ser válida en PocketBase.\n');

console.log('¿Quieres que intente restablecer la contraseña ahora con una contraseña temporal?\n');
console.log('AVISO: Esto solo funcionará si el contenedor de PocketBase está corriendo.');