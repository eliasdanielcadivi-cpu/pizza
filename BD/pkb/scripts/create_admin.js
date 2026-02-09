const PocketBase = require('pocketbase/cjs');

// Configuration
const POCKETBASE_URL = process.env.POCKETBASE_URL || 'http://localhost:8090';
const ADMIN_EMAIL = process.env.ADMIN_EMAIL || 'admin@pizzaproject.local';
const ADMIN_PASSWORD = process.env.ADMIN_PASSWORD || 'SuperSecurePassword123!';
const MAX_RETRIES = 30;
const RETRY_DELAY = 2000; // 2 seconds

/**
 * Wait for PocketBase to be ready
 */
async function waitForPocketBase() {
    const pb = new PocketBase(POCKETBASE_URL);
    
    for (let i = 0; i < MAX_RETRIES; i++) {
        try {
            await pb.send('/api/health', {
                method: 'GET',
            });
            console.log('✓ PocketBase is ready');
            return true;
        } catch (error) {
            console.log(`⏳ Waiting for PocketBase to be ready... (${i + 1}/${MAX_RETRIES})`);
            await new Promise(resolve => setTimeout(resolve, RETRY_DELAY));
        }
    }
    
    throw new Error('PocketBase did not become ready within the expected time');
}

/**
 * Check if admin already exists
 */
async function adminExists(email) {
    const pb = new PocketBase(POCKETBASE_URL);
    
    try {
        // Try to authenticate with the admin credentials
        await pb.admins.authWithPassword(email, process.env.ADMIN_PASSWORD || 'SuperSecurePassword123!');
        console.log('✓ Admin already exists and is authenticated');
        return true;
    } catch (error) {
        // If authentication fails, admin might not exist yet
        console.log('ℹ Admin does not exist yet, proceeding with creation...');
        return false;
    }
}

/**
 * Create admin account
 */
async function createAdmin() {
    const pb = new PocketBase(POCKETBASE_URL);
    
    try {
        console.log(`Creating admin with email: ${ADMIN_EMAIL}`);
        
        const adminData = await pb.admins.create({
            email: ADMIN_EMAIL,
            password: ADMIN_PASSWORD,
            passwordConfirm: ADMIN_PASSWORD,
        });
        
        console.log('✓ Superadmin created successfully');
        console.log(`Admin ID: ${adminData.id}`);
        console.log(`Admin Email: ${adminData.email}`);
        
        return adminData;
    } catch (error) {
        if (error.data?.data?.email?.code === 'validation_duplicate') {
            console.log('⚠ Admin already exists');
            return null;
        } else {
            console.error('❌ Error creating admin:', error.message);
            throw error;
        }
    }
}

/**
 * Main function
 */
async function main() {
    try {
        console.log('🚀 Starting PocketBase admin initialization...');
        
        // Wait for PocketBase to be ready
        await waitForPocketBase();
        
        // Check if admin already exists
        const exists = await adminExists(ADMIN_EMAIL);
        if (!exists) {
            // Create the admin account
            await createAdmin();
        }
        
        console.log('✅ PocketBase admin initialization completed successfully');
    } catch (error) {
        console.error('❌ Error during initialization:', error.message);
        process.exit(1);
    }
}

// Run the main function
if (require.main === module) {
    main();
}

module.exports = { waitForPocketBase, adminExists, createAdmin };