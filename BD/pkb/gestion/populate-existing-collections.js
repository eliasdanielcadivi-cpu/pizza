const PocketBase = require('pocketbase/cjs');

async function populateExistingCollections() {
  const pb = new PocketBase('http://localhost:8090');
  
  console.log('=== POPULATING EXISTING COLLECTIONS WITH DATA ===\n');
  
  try {
    // Authenticate
    await pb.admins.authWithPassword('admin@pizzaproject.local', 'SuperSecurePassword123!');
    console.log('✓ Authentication successful\n');
  } catch (error) {
    console.error('❌ Authentication failed:', error.message);
    return;
  }
  
  console.log('=== CREATING RECORDS IN EXISTING COLLECTIONS ===');
  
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

  // Now try to create the orders collection with relations
  console.log('\n=== CREATING ORDERS COLLECTION WITH RELATIONS ===');
  
  try {
    // Get the collection IDs for relations
    const collections = await pb.collections.getFullList();
    const productCollection = collections.find(c => c.name === 'products');
    const customerCollection = collections.find(c => c.name === 'customers');
    
    if (!productCollection || !customerCollection) {
      console.error('❌ Could not find product or customer collections for orders relation');
      return;
    }
    
    console.log(`Found collection IDs - Products: ${productCollection.id}, Customers: ${customerCollection.id}`);
    
    // Create orders collection with proper relations
    const ordersCollection = await pb.collections.create({
      "name": "orders",
      "type": "base",
      "fields": [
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
    });
    
    console.log(`✓ Created orders collection with ${ordersCollection.fields.length} fields including relations`);
    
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
  } catch (error) {
    console.error('❌ Error creating orders collection:', error.message);
    console.error('Error details:', error);
  }
  
  console.log('\n=== FINAL VERIFICATION ===');
  
  // Verify all collections have data
  try {
    const productsCount = await pb.collection('products').getList(1, 1);
    const customersCount = await pb.collection('customers').getList(1, 1);
    const ordersCount = await pb.collection('orders').getList(1, 1);
    
    console.log(`Final counts: Products: ${productsCount.totalItems}, Customers: ${customersCount.totalItems}, Orders: ${ordersCount.totalItems}`);
    
    // Test a sample record from each collection
    if (productsCount.totalItems > 0) {
      const sampleProduct = await pb.collection('products').getFullList({perPage: 1});
      if (sampleProduct.length > 0) {
        console.log(`Sample product: "${sampleProduct[0].name}", Price: $${sampleProduct[0].price}, Category: "${sampleProduct[0].category}"`);
      }
    }
    
    if (customersCount.totalItems > 0) {
      const sampleCustomer = await pb.collection('customers').getFullList({perPage: 1});
      if (sampleCustomer.length > 0) {
        console.log(`Sample customer: "${sampleCustomer[0].firstName} ${sampleCustomer[0].lastName}", Email: "${sampleCustomer[0].email}", Phone: "${sampleCustomer[0].phone}"`);
      }
    }
    
    if (ordersCount.totalItems > 0) {
      const sampleOrder = await pb.collection('orders').getFullList({perPage: 1});
      if (sampleOrder.length > 0) {
        console.log(`Sample order: ID ${sampleOrder[0].id}, Quantity: ${sampleOrder[0].quantity}, Status: "${sampleOrder[0].status}", Total: $${sampleOrder[0].totalPrice}`);
      }
    }
  } catch (error) {
    console.error('Error during final verification:', error.message);
  }
  
  console.log('\n✅ Data population completed!');
}

// Run the function
populateExistingCollections().catch(console.error);