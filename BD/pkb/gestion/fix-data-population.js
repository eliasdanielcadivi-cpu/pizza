const PocketBase = require('pocketbase/cjs');

async function fixDataPopulation() {
  const pb = new PocketBase('http://localhost:8090');
  
  console.log('=== FIXING DATA POPULATION IN POCKETBASE ===\n');
  
  try {
    // Authenticate
    await pb.admins.authWithPassword('admin@pizzaproject.local', 'SuperSecurePassword123!');
    console.log('✓ Authentication successful\n');
  } catch (error) {
    console.error('❌ Authentication failed:', error.message);
    return;
  }
  
  // Clear existing data first
  console.log('=== CLEARING EXISTING DATA ===');
  
  try {
    // Get all existing records and delete them
    const products = await pb.collection('products').getFullList();
    console.log(`Deleting ${products.length} existing products...`);
    for (const product of products) {
      await pb.collection('products').delete(product.id);
      console.log(`  - Deleted product: ${product.id}`);
    }
    
    const customers = await pb.collection('customers').getFullList();
    console.log(`Deleting ${customers.length} existing customers...`);
    for (const customer of customers) {
      await pb.collection('customers').delete(customer.id);
      console.log(`  - Deleted customer: ${customer.id}`);
    }
    
    const orders = await pb.collection('orders').getFullList();
    console.log(`Deleting ${orders.length} existing orders...`);
    for (const order of orders) {
      await pb.collection('orders').delete(order.id);
      console.log(`  - Deleted order: ${order.id}`);
    }
    
    console.log('✓ All existing data cleared\n');
  } catch (error) {
    console.error('❌ Error clearing data:', error.message);
    return;
  }
  
  // Now populate with correct data
  console.log('=== POPULATING WITH CORRECT DATA ===');
  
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
    
    console.log('\n✅ Data population fix completed successfully!');
  } catch (error) {
    console.error('❌ Error during data population:', error.message);
  }
}

// Run the fix
fixDataPopulation().catch(console.error);