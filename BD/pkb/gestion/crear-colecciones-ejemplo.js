const PocketBase = require('pocketbase/cjs');

// Configuration - connecting to the existing PocketBase instance
const POCKETBASE_URL = 'http://localhost:8090'; // This matches the port mapping from the original docker-compose
const ADMIN_EMAIL = 'admin@pizzaproject.local'; // Using a standard admin email
const ADMIN_PASSWORD = 'SuperSecurePassword123!'; // Using a standard admin password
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
 * Try the newly created superuser first, then fall back to other credentials
 */
async function authenticate(pb) {
    // First, try the superuser account we just created
    const superuserEmail = 'admin@pizzaproject.local';
    const superuserPassword = 'SuperSecurePassword123!';

    try {
        console.log(`Trying to authenticate as superuser: ${superuserEmail}`);
        const authData = await pb.admins.authWithPassword(superuserEmail, superuserPassword);
        console.log(`✓ Superuser authentication successful with ${superuserEmail}`);
        return authData;
    } catch (error) {
        console.log(`⚠ Superuser authentication failed with ${superuserEmail}:`, error.message);
    }

    // If superuser fails, try the obrero credentials
    const obreroEmail = 'elprofesorverdad@gmail.com';
    const obreroPassword = 'Copa007copa.';

    try {
        console.log(`Trying to authenticate as: ${obreroEmail}`);
        const authData = await pb.admins.authWithPassword(obreroEmail, obreroPassword);
        console.log(`✓ Admin authentication successful with ${obreroEmail}`);
        return authData;
    } catch (error) {
        console.log(`⚠ Authentication failed with ${obreroEmail}:`, error.message);

        // If all known credentials fail, try to create a new admin
        console.log('⚠ All known credentials failed. Attempting to create admin...');

        try {
            const adminData = await pb.admins.create({
                email: ADMIN_EMAIL,
                password: ADMIN_PASSWORD,
                passwordConfirm: ADMIN_PASSWORD,
            });
            console.log('✓ New admin account created successfully');

            // Re-authenticate with the new account
            const authData = await pb.admins.authWithPassword(ADMIN_EMAIL, ADMIN_PASSWORD);
            console.log('✓ Authenticated with new admin account');
            return authData;
        } catch (createError) {
            console.error('❌ Failed to create admin account:', createError.message);
            throw new Error('Could not authenticate or create admin account');
        }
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
            console.log('Existing collections:', existingNames);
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
    // First create products and customers collections
    const basicCollections = [
        {
            "name": "products",
            "schema": [
                {
                    "name": "name",
                    "type": "text",
                    "options": {
                        "min": null,
                        "max": null,
                        "pattern": ""
                    }
                },
                {
                    "name": "description",
                    "type": "text",
                    "options": {
                        "min": null,
                        "max": null,
                        "pattern": ""
                    }
                },
                {
                    "name": "price",
                    "type": "number",
                    "options": {
                        "min": null,
                        "max": null,
                        "pattern": ""
                    }
                },
                {
                    "name": "category",
                    "type": "text",
                    "options": {
                        "min": null,
                        "max": null,
                        "pattern": ""
                    }
                },
                {
                    "name": "image",
                    "type": "file",
                    "options": {
                        "maxSelect": 1,
                        "maxSize": 5242880,
                        "mimeTypes": [
                            "image/jpg",
                            "image/jpeg",
                            "image/png",
                            "image/svg+xml",
                            "image/gif"
                        ]
                    }
                }
            ],
            "indexes": [],
            "listRule": "",
            "viewRule": "",
            "createRule": null,
            "updateRule": null,
            "deleteRule": null,
            "options": {}
        },
        {
            "name": "customers",
            "schema": [
                {
                    "name": "firstName",
                    "type": "text",
                    "options": {
                        "min": null,
                        "max": null,
                        "pattern": ""
                    }
                },
                {
                    "name": "lastName",
                    "type": "text",
                    "options": {
                        "min": null,
                        "max": null,
                        "pattern": ""
                    }
                },
                {
                    "name": "email",
                    "type": "email",
                    "options": {
                        "exceptDomains": null,
                        "onlyDomains": null
                    }
                },
                {
                    "name": "phone",
                    "type": "text",
                    "options": {
                        "min": null,
                        "max": null,
                        "pattern": ""
                    }
                },
                {
                    "name": "address",
                    "type": "text",
                    "options": {
                        "min": null,
                        "max": null,
                        "pattern": ""
                    }
                }
            ],
            "indexes": [],
            "listRule": "",
            "viewRule": "",
            "createRule": null,
            "updateRule": null,
            "deleteRule": null,
            "options": {}
        }
    ];

    // Create basic collections first
    for (const collection of basicCollections) {
        try {
            console.log(`Creating collection: ${collection.name}`);

            // Check if collection already exists
            try {
                const existing = await pb.collections.getFullList().then(collections =>
                    collections.find(c => c.name === collection.name)
                );

                if (existing) {
                    console.log(`⚠ Collection ${collection.name} already exists, skipping...`);
                    continue;
                }
            } catch (error) {
                // Continue with creation if lookup fails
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

    // Now create the orders collection with proper relation IDs
    try {
        console.log('Creating collection: orders');

        // Get the IDs of the collections we just created
        const collections = await pb.collections.getFullList();
        const productCollection = collections.find(c => c.name === 'products');
        const customerCollection = collections.find(c => c.name === 'customers');

        if (!productCollection || !customerCollection) {
            console.log('⚠ Could not find product or customer collections for orders relation');
            return;
        }

        // Check if orders collection already exists
        const existingOrders = collections.find(c => c.name === 'orders');
        if (existingOrders) {
            console.log('⚠ Collection orders already exists, skipping...');
            return;
        }

        // Define the orders collection schema with correct collection IDs
        const ordersCollection = {
            "name": "orders",
            "schema": [
                {
                    "name": "customer",
                    "type": "relation",
                    "options": {
                        "collectionId": customerCollection.id,
                        "cascadeDelete": false,
                        "minSelect": null,
                        "maxSelect": 1,
                        "displayFields": ["firstName", "lastName"]
                    }
                },
                {
                    "name": "product",
                    "type": "relation",
                    "options": {
                        "collectionId": productCollection.id,
                        "cascadeDelete": false,
                        "minSelect": null,
                        "maxSelect": 1,
                        "displayFields": ["name"]
                    }
                },
                {
                    "name": "quantity",
                    "type": "number",
                    "options": {
                        "min": null,
                        "max": null,
                        "pattern": ""
                    }
                },
                {
                    "name": "totalPrice",
                    "type": "number",
                    "options": {
                        "min": null,
                        "max": null,
                        "pattern": ""
                    }
                },
                {
                    "name": "status",
                    "type": "select",
                    "options": {
                        "maxSelect": 1,
                        "values": [
                            "pending",
                            "processing",
                            "shipped",
                            "delivered",
                            "cancelled"
                        ]
                    }
                }
            ],
            "indexes": [],
            "listRule": "",
            "viewRule": "",
            "createRule": null,
            "updateRule": null,
            "deleteRule": null,
            "options": {}
        };

        await pb.collections.create({
            name: ordersCollection.name,
            schema: ordersCollection.schema,
            type: ordersCollection.type || 'base',
            listRule: ordersCollection.listRule,
            viewRule: ordersCollection.viewRule,
            createRule: ordersCollection.createRule,
            updateRule: ordersCollection.updateRule,
            deleteRule: ordersCollection.deleteRule,
            options: ordersCollection.options
        });

        console.log('✓ Collection orders created successfully with proper relations');
    } catch (error) {
        console.error('❌ Error creating orders collection:', error.message);
    }
}

/**
 * Populate collections with example data
 */
async function populateData(pb) {
    // Get collection IDs for relations
    let productCollection, customerCollection;

    try {
        // Use getFullList and filter to find collections by name
        const collections = await pb.collections.getFullList();
        productCollection = collections.find(c => c.name === 'products');
        customerCollection = collections.find(c => c.name === 'customers');

        if (!productCollection || !customerCollection) {
            console.log('⚠ Could not find product or customer collections for relations');
            return;
        }
    } catch (error) {
        console.error('❌ Error getting collection IDs:', error.message);
        return;
    }

    // Update the orders collection schema to include the correct collection IDs for relations
    try {
        const ordersCollection = await pb.collections.getFullList().then(collections =>
            collections.find(c => c.name === 'orders')
        );

        if (!ordersCollection) {
            console.log('⚠ Could not find orders collection for relation updates');
            return;
        }

        // Update the relation fields with the correct collection IDs
        const updatedSchema = ordersCollection.schema.map(field => {
            if (field.name === 'customer' && field.type === 'relation') {
                return {
                    ...field,
                    options: {
                        ...field.options,
                        collectionId: customerCollection.id
                    }
                };
            } else if (field.name === 'product' && field.type === 'relation') {
                return {
                    ...field,
                    options: {
                        ...field.options,
                        collectionId: productCollection.id
                    }
                };
            }
            return field;
        });

        await pb.collections.update(ordersCollection.id, {
            schema: updatedSchema
        });

        console.log('✓ Orders collection relations updated with correct collection IDs');
    } catch (error) {
        console.error('❌ Error updating orders collection relations:', error.message);
    }

    // Create products first
    console.log('📊 Populating products...');
    const productData = [
        {
            "name": "Margherita Pizza",
            "description": "Classic pizza with tomato sauce, mozzarella, and fresh basil",
            "price": 12.99,
            "category": "pizza"
        },
        {
            "name": "Pepperoni Pizza",
            "description": "Delicious pizza topped with spicy pepperoni slices",
            "price": 14.99,
            "category": "pizza"
        },
        {
            "name": "Vegetarian Pizza",
            "description": "Fresh vegetables including bell peppers, onions, mushrooms, and olives on a classic pizza base",
            "price": 13.99,
            "category": "pizza"
        },
        {
            "name": "Caesar Salad",
            "description": "Crisp romaine lettuce with homemade Caesar dressing, croutons, and parmesan cheese",
            "price": 8.99,
            "category": "salad"
        },
        {
            "name": "Garlic Bread",
            "description": "Toasted bread with garlic butter and herbs",
            "price": 4.99,
            "category": "appetizer"
        },
        {
            "name": "Chicken Wings",
            "description": "Spicy buffalo chicken wings served with ranch dressing",
            "price": 11.99,
            "category": "appetizer"
        },
        {
            "name": "Tiramisu",
            "description": "Classic Italian dessert with coffee-soaked ladyfingers and mascarpone cream",
            "price": 6.99,
            "category": "dessert"
        }
    ];

    const createdProducts = [];
    for (const product of productData) {
        try {
            const createdProduct = await pb.collection('products').create(product);
            createdProducts.push(createdProduct);
            console.log(`✓ Product "${product.name}" created (ID: ${createdProduct.id})`);
        } catch (error) {
            console.error(`❌ Error creating product "${product.name}":`, error.message);
        }
    }

    // Create customers
    console.log('👤 Populating customers...');
    const customerData = [
        {
            "firstName": "John",
            "lastName": "Doe",
            "email": "john.doe@example.com",
            "phone": "+1234567890",
            "address": "123 Main St, New York, NY"
        },
        {
            "firstName": "Jane",
            "lastName": "Smith",
            "email": "jane.smith@example.com",
            "phone": "+1987654321",
            "address": "456 Oak Ave, Los Angeles, CA"
        },
        {
            "firstName": "Robert",
            "lastName": "Johnson",
            "email": "robert.johnson@example.com",
            "phone": "+1555666777",
            "address": "789 Pine Rd, Chicago, IL"
        },
        {
            "firstName": "Emily",
            "lastName": "Williams",
            "email": "emily.williams@example.com",
            "phone": "+1444333222",
            "address": "321 Elm St, Houston, TX"
        },
        {
            "firstName": "Michael",
            "lastName": "Brown",
            "email": "michael.brown@example.com",
            "phone": "+1777888999",
            "address": "654 Maple Dr, Phoenix, AZ"
        }
    ];

    const createdCustomers = [];
    for (const customer of customerData) {
        try {
            const createdCustomer = await pb.collection('customers').create(customer);
            createdCustomers.push(createdCustomer);
            console.log(`✓ Customer "${customer.firstName} ${customer.lastName}" created (ID: ${createdCustomer.id})`);
        } catch (error) {
            console.error(`❌ Error creating customer "${customer.firstName} ${customer.lastName}":`, error.message);
        }
    }

    // Create orders
    console.log('🛒 Populating orders...');
    
    // Create sample orders linking to existing records
    if (createdProducts.length > 0 && createdCustomers.length > 0) {
        const orderData = [
            {
                customer: createdCustomers[0].id,  // John Doe
                product: createdProducts[0].id,    // Margherita Pizza
                quantity: 1,
                totalPrice: createdProducts[0].price,
                status: 'delivered'
            },
            {
                customer: createdCustomers[1].id,  // Jane Smith
                product: createdProducts[1].id,    // Pepperoni Pizza
                quantity: 2,
                totalPrice: createdProducts[1].price * 2,
                status: 'processing'
            },
            {
                customer: createdCustomers[2].id,  // Robert Johnson
                product: createdProducts[2].id,    // Vegetarian Pizza
                quantity: 1,
                totalPrice: createdProducts[2].price,
                status: 'pending'
            },
            {
                customer: createdCustomers[3].id,  // Emily Williams
                product: createdProducts[3].id,    // Caesar Salad
                quantity: 1,
                totalPrice: createdProducts[3].price,
                status: 'delivered'
            },
            {
                customer: createdCustomers[4].id,  // Michael Brown
                product: createdProducts[4].id,    // Garlic Bread
                quantity: 3,
                totalPrice: createdProducts[4].price * 3,
                status: 'shipped'
            },
            {
                customer: createdCustomers[0].id,  // John Doe
                product: createdProducts[6].id,    // Tiramisu
                quantity: 2,
                totalPrice: createdProducts[6].price * 2,
                status: 'delivered'
            }
        ];

        for (const order of orderData) {
            try {
                const createdOrder = await pb.collection('orders').create(order);
                const customer = createdCustomers.find(c => c.id === order.customer);
                const product = createdProducts.find(p => p.id === order.product);
                
                console.log(`✓ Order created: ${customer.firstName} ${customer.lastName} ordered ${order.quantity}x ${product.name} (Status: ${order.status})`);
            } catch (error) {
                console.error('❌ Error creating order:', error.message);
            }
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
        console.log('🚀 Starting PocketBase example data initialization for existing instance...');
        
        // Wait for PocketBase to be ready
        const pb = await waitForPocketBase();
        
        // Authenticate as admin
        await authenticate(pb);
        
        // Check if collections already exist
        const exist = await collectionsExist(pb);
        if (!exist) {
            // Create collections
            await createCollections(pb);
            
            // Wait a bit for collections to be fully created
            await new Promise(resolve => setTimeout(resolve, 2000));
            
            // Populate with example data
            await populateData(pb);
        } else {
            console.log('ℹ Skipping data population - collections already exist');
        }
        
        console.log('✅ PocketBase example data initialization completed successfully');
        console.log('📋 You can now access your PocketBase instance at http://localhost:8090/_/');
        console.log(`👤 Admin login: ${ADMIN_EMAIL}`);
        console.log(`🔑 Admin password: ${ADMIN_PASSWORD}`);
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