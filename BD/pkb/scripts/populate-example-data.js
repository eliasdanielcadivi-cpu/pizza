const PocketBase = require('pocketbase/cjs');
const fs = require('fs').promises;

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
            return pb;
        } catch (error) {
            console.log(`⏳ Waiting for PocketBase to be ready... (${i + 1}/${MAX_RETRIES})`);
            await new Promise(resolve => setTimeout(resolve, RETRY_DELAY));
        }
    }
    
    throw new Error('PocketBase did not become ready within the expected time');
}

/**
 * Authenticate as admin
 */
async function authenticate(pb) {
    try {
        console.log(`Authenticating as admin: ${ADMIN_EMAIL}`);
        const authData = await pb.admins.authWithPassword(ADMIN_EMAIL, ADMIN_PASSWORD);
        console.log('✓ Admin authentication successful');
        return authData;
    } catch (error) {
        console.error('❌ Admin authentication failed:', error.message);
        throw error;
    }
}

/**
 * Check if collections already exist
 */
async function collectionsExist(pb) {
    try {
        const collections = await pb.collections.getFullList({
            sort: '-created'
        });
        
        const requiredCollections = ['products', 'customers', 'orders'];
        const existingNames = collections.map(c => c.name);
        
        const allExist = requiredCollections.every(name => existingNames.includes(name));
        
        if (allExist) {
            console.log('ℹ All required collections already exist');
            return true;
        } else {
            console.log('ℹ Some collections are missing, proceeding with creation...');
            return false;
        }
    } catch (error) {
        console.error('❌ Error checking collections:', error.message);
        return false;
    }
}

/**
 * Create collections from schema
 */
async function createCollections(pb) {
    const config = JSON.parse(await fs.readFile('./config/example-data.json', 'utf8'));
    
    for (const collection of config.collections) {
        try {
            console.log(`Creating collection: ${collection.name}`);
            
            // Check if collection already exists
            try {
                const existing = await pb.collections.getByNameOrId(collection.name);
                console.log(`⚠ Collection ${collection.name} already exists, skipping...`);
                continue;
            } catch (error) {
                // Collection doesn't exist, proceed with creation
            }
            
            await pb.collections.create({
                name: collection.name,
                schema: collection.schema,
                type: collection.type || 'base', // default to 'base' if not specified
                listRule: collection.listRule,
                viewRule: collection.viewRule,
                createRule: collection.createRule,
                updateRule: collection.updateRule,
                deleteRule: collection.deleteRule,
                options: collection.options
            });
            
            console.log(`✓ Collection ${collection.name} created successfully`);
        } catch (error) {
            console.error(`❌ Error creating collection ${collection.name}:`, error.message);
        }
    }
}

/**
 * Populate collections with example data
 */
async function populateData(pb) {
    const config = JSON.parse(await fs.readFile('./config/example-data.json', 'utf8'));
    
    // Create products first
    console.log('📊 Populating products...');
    for (const product of config.records.products) {
        try {
            await pb.collection('products').create(product);
            console.log(`✓ Product "${product.name}" created`);
        } catch (error) {
            console.error(`❌ Error creating product "${product.name}":`, error.message);
        }
    }
    
    // Create customers
    console.log('👤 Populating customers...');
    for (const customer of config.records.customers) {
        try {
            await pb.collection('customers').create(customer);
            console.log(`✓ Customer "${customer.firstName} ${customer.lastName}" created`);
        } catch (error) {
            console.error(`❌ Error creating customer "${customer.firstName} ${customer.lastName}":`, error.message);
        }
    }
    
    // Create orders
    console.log('🛒 Populating orders...');
    
    // Get all products and customers to create relationships
    const products = await pb.collection('products').getFullList();
    const customers = await pb.collection('customers').getFullList();
    
    // Create sample orders linking to existing records
    if (products.length > 0 && customers.length > 0) {
        // Order 1: John Doe orders Margherita Pizza
        try {
            await pb.collection('orders').create({
                customer: customers[0].id,
                product: products[0].id,
                quantity: 1,
                totalPrice: products[0].price,
                status: 'delivered'
            });
            console.log(`✓ Order created: ${customers[0].firstName} ordered ${products[0].name}`);
        } catch (error) {
            console.error('❌ Error creating order:', error.message);
        }
        
        // Order 2: Jane Smith orders 2 Pepperoni Pizzas
        try {
            await pb.collection('orders').create({
                customer: customers[1].id,
                product: products[1].id,
                quantity: 2,
                totalPrice: products[1].price * 2,
                status: 'processing'
            });
            console.log(`✓ Order created: ${customers[1].firstName} ordered 2x ${products[1].name}`);
        } catch (error) {
            console.error('❌ Error creating order:', error.message);
        }
        
        // Order 3: Robert Johnson orders Vegetarian Pizza
        try {
            await pb.collection('orders').create({
                customer: customers[2].id,
                product: products[2].id,
                quantity: 1,
                totalPrice: products[2].price,
                status: 'pending'
            });
            console.log(`✓ Order created: ${customers[2].firstName} ordered ${products[2].name}`);
        } catch (error) {
            console.error('❌ Error creating order:', error.message);
        }
    } else {
        console.log('⚠ Cannot create orders - need products and customers first');
    }
}

/**
 * Main function
 */
async function main() {
    try {
        console.log('🚀 Starting PocketBase example data initialization...');
        
        // Wait for PocketBase to be ready
        const pb = await waitForPocketBase();
        
        // Authenticate as admin
        await authenticate(pb);
        
        // Check if collections already exist
        const exist = await collectionsExist(pb);
        if (!exist) {
            // Create collections
            await createCollections(pb);
            
            // Populate with example data
            await populateData(pb);
        } else {
            console.log('ℹ Skipping data population - collections already exist');
        }
        
        console.log('✅ PocketBase example data initialization completed successfully');
    } catch (error) {
        console.error('❌ Error during initialization:', error.message);
        process.exit(1);
    }
}

// Run the main function
if (require.main === module) {
    main();
}

module.exports = { waitForPocketBase, authenticate, createCollections, populateData };