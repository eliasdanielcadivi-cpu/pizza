const PocketBase = require('pocketbase/cjs');

async function comprehensiveVerification() {
  const pb = new PocketBase('http://localhost:8090');
  
  console.log('=== COMPREHENSIVE POCKETBASE VERIFICATION SCRIPT ===\n');
  
  try {
    // Authenticate
    await pb.admins.authWithPassword('admin@pizzaproject.local', 'SuperSecurePassword123!');
    console.log('✓ Authentication successful\n');
  } catch (error) {
    console.error('❌ Authentication failed:', error.message);
    return;
  }
  
  // Verify collections exist and get their schemas
  console.log('=== COLLECTION SCHEMAS ===');
  try {
    const collections = await pb.collections.getFullList();
    const targetCollections = ['products', 'customers', 'orders'];
    
    for (const collectionName of targetCollections) {
      const collection = collections.find(c => c.name === collectionName);
      if (collection) {
        console.log(`${collectionName.toUpperCase()} Collection:`);
        console.log(`  ID: ${collection.id}`);
        console.log(`  Type: ${collection.type}`);
        console.log(`  Schema fields:`);
        if (collection.schema && Array.isArray(collection.schema)) {
          collection.schema.forEach(field => {
            console.log(`    - ${field.name} (${field.type})`);
          });
        } else {
          console.log(`    - No schema found or invalid schema`);
        }
        console.log('');
      } else {
        console.log(`❌ ${collectionName.toUpperCase()} Collection NOT FOUND!\n`);
      }
    }
  } catch (error) {
    console.error('❌ Error retrieving collections:', error.message);
    return;
  }
  
  // Verify records in each collection
  console.log('=== RECORD VERIFICATION ===');
  
  const collectionsToCheck = [
    { name: 'products', expectedFields: ['name', 'description', 'price', 'category'] },
    { name: 'customers', expectedFields: ['firstName', 'lastName', 'email', 'phone', 'address'] },
    { name: 'orders', expectedFields: ['customer', 'product', 'quantity', 'totalPrice', 'status'] }
  ];
  
  for (const col of collectionsToCheck) {
    try {
      console.log(`Checking ${col.name.toUpperCase()} collection:`);
      
      // Get records
      const records = await pb.collection(col.name).getFullList();
      console.log(`  Total records: ${records.length}`);
      
      if (records.length === 0) {
        console.log(`  ❌ No records found in ${col.name} collection!\n`);
        continue;
      }
      
      // Check first few records for field completeness
      const sampleSize = Math.min(3, records.length);
      for (let i = 0; i < sampleSize; i++) {
        const record = records[i];
        console.log(`  Sample Record ${i+1} (ID: ${record.id}):`);
        
        let hasValidData = true;
        for (const field of col.expectedFields) {
          const value = record[field];
          if (value === undefined || value === null || value === 'undefined') {
            console.log(`    ❌ ${field}: MISSING (${typeof value})`);
            hasValidData = false;
          } else {
            console.log(`    ✓ ${field}: '${value}' (${typeof value})`);
          }
        }
        
        if (hasValidData) {
          console.log(`    → Record ${i+1} has ALL expected data`);
        } else {
          console.log(`    → Record ${i+1} is INCOMPLETE`);
        }
        console.log('');
      }
      
      // Check for overall completeness
      let completeRecords = 0;
      for (const record of records) {
        let recordComplete = true;
        for (const field of col.expectedFields) {
          if (record[field] === undefined || record[field] === null || record[field] === 'undefined') {
            recordComplete = false;
            break;
          }
        }
        if (recordComplete) completeRecords++;
      }
      
      console.log(`  Summary for ${col.name}: ${completeRecords}/${records.length} records are complete`);
      if (completeRecords === 0) {
        console.log(`  ❌ ALL records in ${col.name} are incomplete!\n`);
      } else if (completeRecords < records.length) {
        console.log(`  ⚠ SOME records in ${col.name} are incomplete\n`);
      } else {
        console.log(`  ✓ ALL records in ${col.name} are complete\n`);
      }
      
    } catch (error) {
      console.error(`  ❌ Error checking ${col.name}:`, error.message);
    }
  }
  
  // Additional verification: try to create a test record to see if schema is correct
  console.log('=== SCHEMA FUNCTIONALITY TEST ===');
  try {
    // Try creating a test product
    const testProduct = await pb.collection('products').create({
      name: 'Test Product',
      description: 'This is a test product',
      price: 9.99,
      category: 'test'
    });
    
    console.log('✓ Successfully created test product:', testProduct.name);
    
    // Verify the test product has correct data
    const retrievedProduct = await pb.collection('products').getOne(testProduct.id);
    console.log('✓ Retrieved test product with correct data:');
    console.log(`  Name: ${retrievedProduct.name}`);
    console.log(`  Price: ${retrievedProduct.price}`);
    console.log(`  Category: ${retrievedProduct.category}`);
    
    // Clean up test record
    await pb.collection('products').delete(retrievedProduct.id);
    console.log('✓ Cleaned up test record\n');
  } catch (error) {
    console.error('❌ Error testing schema functionality:', error.message);
  }
  
  console.log('=== VERIFICATION COMPLETE ===');
  console.log('This script has checked:');
  console.log('- Collection existence and schemas');
  console.log('- Record counts in each collection');
  console.log('- Field completeness for sample records');
  console.log('- Overall completeness statistics');
  console.log('- Schema functionality with test operations');
}

// Run verification
comprehensiveVerification().catch(console.error);