const PocketBase = require('pocketbase/cjs');

// Configuration
const POCKETBASE_URL = 'http://localhost:8090';
const ADMIN_EMAIL = 'admin@pizzaproject.local';
const ADMIN_PASSWORD = 'SuperSecurePassword123!';
const MAX_RETRIES = 10;
const RETRY_DELAY = 1000;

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
        return pb; // Return the authenticated pb instance
    } catch (error) {
        console.error('❌ Admin authentication failed:', error.message);
        throw error;
    }
}

/**
 * Add more detailed test data to collections
 */
async function addDetailedTestData(pb) {
    console.log('📊 Adding detailed test data to collections...');
    
    // Add more products
    const moreProducts = [
        {
            "name": "Hawaiian Pizza",
            "description": "Classic pizza with ham and pineapple",
            "price": 15.99,
            "category": "pizza"
        },
        {
            "name": "Meat Lovers Pizza",
            "description": "Loaded with pepperoni, sausage, bacon, and ham",
            "price": 18.99,
            "category": "pizza"
        },
        {
            "name": "Greek Salad",
            "description": "Mixed greens with feta cheese, olives, and Greek dressing",
            "price": 9.99,
            "category": "salad"
        },
        {
            "name": "Coca Cola",
            "description": "Cold soft drink",
            "price": 2.99,
            "category": "drink"
        },
        {
            "name": "Ice Cream",
            "description": "Vanilla ice cream with chocolate sauce",
            "price": 5.99,
            "category": "dessert"
        }
    ];
    
    console.log('Adding more products...');
    for (const product of moreProducts) {
        try {
            await pb.collection('products').create(product);
            console.log(`✓ Added product: ${product.name}`);
        } catch (error) {
            console.error(`❌ Error adding product ${product.name}:`, error.message);
        }
    }
    
    // Add more customers
    const moreCustomers = [
        {
            "firstName": "Sarah",
            "lastName": "Connor",
            "email": "sarah.connor@example.com",
            "phone": "+11112223333",
            "address": "1001 Tech Ave, Cyberdyne, CA"
        },
        {
            "firstName": "Tony",
            "lastName": "Stark",
            "email": "tony.stark@example.com",
            "phone": "+14445556666",
            "address": "10880 Malibu Point, Malibu, CA"
        },
        {
            "firstName": "Bruce",
            "lastName": "Wayne",
            "email": "bruce.wayne@example.com",
            "phone": "+17778889999",
            "address": "1007 Mountain Drive, Gotham, NY"
        }
    ];
    
    console.log('Adding more customers...');
    for (const customer of moreCustomers) {
        try {
            await pb.collection('customers').create(customer);
            console.log(`✓ Added customer: ${customer.firstName} ${customer.lastName}`);
        } catch (error) {
            console.error(`❌ Error adding customer ${customer.firstName}:`, error.message);
        }
    }
    
    // Add more orders (first get the new records to link)
    const products = await pb.collection('products').getFullList();
    const customers = await pb.collection('customers').getFullList();
    
    const moreOrders = [
        {
            customer: customers[customers.length - 1].id,  // Last added customer (Bruce Wayne)
            product: products[products.length - 1].id,    // Last added product (Ice Cream)
            quantity: 1,
            totalPrice: products[products.length - 1].price,
            status: 'delivered'
        },
        {
            customer: customers[customers.length - 2].id,  // Second to last (Tony Stark)
            product: products[products.length - 3].id,    // Third to last (Greek Salad)
            quantity: 2,
            totalPrice: products[products.length - 3].price * 2,
            status: 'processing'
        },
        {
            customer: customers[customers.length - 3].id,  // Third to last (Sarah Connor)
            product: products[1].id,                       // Second product (Pepperoni Pizza)
            quantity: 3,
            totalPrice: products[1].price * 3,
            status: 'shipped'
        }
    ];
    
    console.log('Adding more orders...');
    for (const order of moreOrders) {
        try {
            await pb.collection('orders').create(order);
            const customer = customers.find(c => c.id === order.customer);
            const product = products.find(p => p.id === order.product);
            console.log(`✓ Added order: ${customer.firstName} ${customer.lastName} ordered ${order.quantity}x ${product.name}`);
        } catch (error) {
            console.error('❌ Error adding order:', error.message);
        }
    }
    
    console.log('✅ Detailed test data added successfully');
}

/**
 * Display collection statistics
 */
async function displayStats(pb) {
    console.log('\n📈 Collection Statistics:');
    
    try {
        const productCount = await pb.collection('products').getList(1, 1);
        console.log(`- Products: ${productCount.totalItems} items`);
        
        const customerCount = await pb.collection('customers').getList(1, 1);
        console.log(`- Customers: ${customerCount.totalItems} items`);
        
        const orderCount = await pb.collection('orders').getList(1, 1);
        console.log(`- Orders: ${orderCount.totalItems} items`);
    } catch (error) {
        console.error('❌ Error getting collection stats:', error.message);
    }
}

/**
 * Main function
 */
async function main() {
    try {
        console.log('🚀 Starting detailed test data insertion...');
        
        // Wait for PocketBase to be ready
        const pb = await waitForPocketBase();
        
        // Authenticate as admin
        const authenticatedPb = await authenticate(pb);
        
        // Add detailed test data
        await addDetailedTestData(authenticatedPb);
        
        // Display statistics
        await displayStats(authenticatedPb);
        
        console.log('\n✅ Detailed test data insertion completed successfully');
    } catch (error) {
        console.error('❌ Error during test data insertion:', error.message);
        process.exit(1);
    }
}

// Run the main function
if (require.main === module) {
    main();
}

module.exports = { waitForPocketBase, authenticate, addDetailedTestData, displayStats };