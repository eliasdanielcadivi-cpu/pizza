const PocketBase = require('pocketbase/cjs');

async function fixCollectionsAndDataCorrectly() {
  const pb = new PocketBase('http://localhost:8090');
  
  console.log('=== FIXING COLLECTIONS AND DATA CORRECTLY ===\n');
  
  try {
    // Authenticate
    await pb.admins.authWithPassword('admin@pizzaproject.local', 'SuperSecurePassword123!');
    console.log('✓ Authentication successful\n');
  } catch (error) {
    console.error('❌ Authentication failed:', error.message);
    return;
  }
  
  // Delete any existing collections if they exist
  console.log('=== CLEANING UP EXISTING COLLECTIONS ===');
  
  const collectionsToDelete = ['products', 'customers', 'orders'];
  
  for (const collectionName of collectionsToDelete) {
    try {
      // Find the collection by name
      const collections = await pb.collections.getFullList();
      const collection = collections.find(c => c.name === collectionName);
      
      if (collection) {
        await pb.collections.delete(collection.id);
        console.log(`✓ Deleted collection: ${collectionName} (${collection.id})`);
      } else {
        console.log(`- Collection ${collectionName} not found, skipping...`);
      }
    } catch (error) {
      console.log(`- Collection ${collectionName} not found or error:`, error.message);
    }
  }
  
  console.log('\n=== CREATING BASE COLLECTIONS ===');
  
  // Create products collection with proper schema
  try {
    const productsCollection = await pb.collections.create({
      "name": "products",
      "type": "base",
      "fields": [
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
    });
    
    console.log(`✓ Created products collection with ${productsCollection.fields.length} fields`);
  } catch (error) {
    console.error('❌ Error creating products collection:', error.message);
    return;
  }
  
  // Create customers collection with proper schema
  try {
    const customersCollection = await pb.collections.create({
      "name": "customers",
      "type": "base",
      "fields": [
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
    });
    
    console.log(`✓ Created customers collection with ${customersCollection.fields.length} fields`);
  } catch (error) {
    console.error('❌ Error creating customers collection:', error.message);
    return;
  }
  
  // Create orders collection first without relations
  try {
    const ordersCollection = await pb.collections.create({
      "name": "orders",
      "type": "base",
      "fields": [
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
    });
    
    console.log(`✓ Created orders collection with ${ordersCollection.fields.length} fields (relations to be added)`);
  } catch (error) {
    console.error('❌ Error creating orders collection:', error.message);
    return;
  }
  
  // Now update the orders collection to add relation fields with correct collection IDs
  console.log('\n=== UPDATING ORDERS COLLECTION WITH RELATIONS ===');
  
  try {
    // Get the collection IDs for relations
    const collections = await pb.collections.getFullList();
    const productCollection = collections.find(c => c.name === 'products');
    const customerCollection = collections.find(c => c.name === 'customers');
    const ordersCollection = collections.find(c => c.name === 'orders');
    
    if (!productCollection || !customerCollection || !ordersCollection) {
      console.error('❌ Could not find all required collections for relations');
      return;
    }
    
    // Update the orders collection to add relation fields
    const updatedFields = [
      ...ordersCollection.fields, // Keep existing fields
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
      }
    ];
    
    const updatedOrdersCollection = await pb.collections.update(ordersCollection.id, {
      "fields": updatedFields
    });
    
    console.log(`✓ Updated orders collection with relations. Total fields: ${updatedOrdersCollection.fields.length}`);
  } catch (error) {
    console.error('❌ Error updating orders collection with relations:', error.message);
    return;
  }
  
  console.log('\n=== POPULATING WITH CORRECT DATA ===');
  
  try {
    // Create products
    console.log('Creating products...');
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
      }
    ];

    const createdProducts = [];
    for (const product of productData) {
      try {
        const createdProduct = await pb.collection('products').create(product);
        createdProducts.push(createdProduct);
        console.log(`  ✓ Created product: "${createdProduct.name}" (ID: ${createdProduct.id}) - $${createdProduct.price}`);
      } catch (error) {
        console.error(`  ❌ Error creating product "${product.name}":`, error.message);
      }
    }

    // Create customers
    console.log('\nCreating customers...');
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
      }
    ];

    const createdCustomers = [];
    for (const customer of customerData) {
      try {
        const createdCustomer = await pb.collection('customers').create(customer);
        createdCustomers.push(createdCustomer);
        console.log(`  ✓ Created customer: "${createdCustomer.firstName} ${createdCustomer.lastName}" (ID: ${createdCustomer.id}) - ${createdCustomer.email}`);
      } catch (error) {
        console.error(`  ❌ Error creating customer "${customer.firstName} ${customer.lastName}":`, error.message);
      }
    }

    // Create orders
    console.log('\nCreating orders...');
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
        }
      ];

      for (const order of orderData) {
        try {
          const createdOrder = await pb.collection('orders').create(order);
          const customer = createdCustomers.find(c => c.id === order.customer);
          const product = createdProducts.find(p => p.id === order.product);

          console.log(`  ✓ Created order: ${customer.firstName} ${customer.lastName} ordered ${order.quantity}x ${product.name} (Status: ${order.status}) - $${order.totalPrice}`);
        } catch (error) {
          console.error('  ❌ Error creating order:', error.message);
        }
      }
    } else {
      console.log('⚠ Cannot create orders - need products and customers first');
    }
    
    console.log('\n✅ Collections and data fix completed successfully!');
  } catch (error) {
    console.error('❌ Error during data population:', error.message);
  }
}

// Run the fix
fixCollectionsAndDataCorrectly().catch(console.error);