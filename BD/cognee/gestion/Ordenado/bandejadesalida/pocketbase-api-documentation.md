# PocketBase API Documentation

## Table of Contents
1. [Authentication](#authentication)
2. [Admin Management](#admin-management)
3. [Collections Management](#collections-management)
4. [Records Management](#records-management)
5. [Files Handling](#files-handling)
6. [Realtime Features](#realtime-features)
7. [Programmatic Database Connection](#programmatic-database-connection)
8. [Superadmin Creation Process](#superadmin-creation-process)
9. [Example Collections Creation](#example-collections-creation)

## Authentication

### Authenticate as Admin

You can authenticate as admin using an email and password. Admins can access everything and API rules don't apply to them.

#### JavaScript
```javascript
import PocketBase from 'pocketbase';

const pb = new PocketBase('http://127.0.0.1:8090');

const authData = await pb.admins.authWithPassword('test@example.com', '1234567890');

// after the above you can also access the auth data from the authStore
console.log(pb.authStore.isValid);
console.log(pb.authStore.token);
console.log(pb.authStore.model.id);

// "logout" the last authenticated account
pb.authStore.clear();
```

#### Dart
```dart
import 'package:pocketbase/pocketbase.dart';

final pb = PocketBase('http://127.0.0.1:8090');

final authData = await pb.admins.authWithPassword('test@example.com', '1234567890');

// after the above you can also access the auth data from the authStore
print(pb.authStore.isValid);
print(pb.authStore.token);
print(pb.authStore.model.id);

// "logout" the last authenticated account
pb.authStore.clear();
```

### Authenticate as App User

The easiest way to authenticate your app users is with their username/email and password.

#### JavaScript
```javascript
import PocketBase from 'pocketbase';

const pb = new PocketBase('https://pocketbase.io');

const authData = await pb.collection('users').authWithPassword('YOUR_USERNAME_OR_EMAIL', '1234567890');

// after the above you can also access the auth data from the authStore
console.log(pb.authStore.isValid);
console.log(pb.authStore.token);
console.log(pb.authStore.model.id);

// "logout" the last authenticated model
pb.authStore.clear();
```

### OAuth2 Integration

PocketBase supports OAuth2 authentication with providers like Google, GitHub, Microsoft, etc.

#### JavaScript (All-in-one method)
```javascript
import PocketBase from 'pocketbase';

const pb = new PocketBase('https://pocketbase.io');

// This method initializes a one-off realtime subscription and will
// open a popup window with the OAuth2 vendor page to authenticate.
const authData = await pb.collection('users').authWithOAuth2({ provider: 'google' });

// after the above you can also access the auth data from the authStore
console.log(pb.authStore.isValid);
console.log(pb.authStore.token);
console.log(pb.authStore.model.id);

// "logout" the last authenticated model
pb.authStore.clear();
```

## Admin Management

### Auth with Password
- **Method**: POST
- **Endpoint**: `/api/admins/auth-with-password`
- **Body Parameters**:
  - `identity` (required): Admin account identifier (email)
  - `password` (required): Admin password

### List Admins
- **Method**: GET
- **Endpoint**: `/api/admins`
- **Query Parameters**:
  - `page`: Page number (default: 1)
  - `perPage`: Items per page (default: 30)
  - `sort`: Sort fields
  - `filter`: Filter expression
  - `fields`: Fields to return

### Create Admin
- **Method**: POST
- **Endpoint**: `/api/admins`
- **Body Parameters**:
  - `id` (optional): Custom admin ID (15 chars)
  - `email` (required): Admin email address
  - `password` (required): Admin password
  - `passwordConfirm` (required): Admin password confirmation
  - `avatar` (optional): Avatar image key (0-9)

### Update Admin
- **Method**: PATCH
- **Endpoint**: `/api/admins/{id}`
- **Body Parameters**:
  - `email` (optional): New admin email
  - `password` (optional): New admin password
  - `passwordConfirm` (optional): New admin password confirmation
  - `avatar` (optional): New avatar key (0-9)

### Delete Admin
- **Method**: DELETE
- **Endpoint**: `/api/admins/{id}`

### Request Password Reset
- **Method**: POST
- **Endpoint**: `/api/admins/request-password-reset`
- **Body Parameters**:
  - `email` (required): Email address to send reset request

### Confirm Password Reset
- **Method**: POST
- **Endpoint**: `/api/admins/confirm-password-reset`
- **Body Parameters**:
  - `token` (required): Token from password reset email
  - `password` (required): New password
  - `passwordConfirm` (required): Password confirmation

## Collections Management

### List Collections
- **Method**: GET
- **Endpoint**: `/api/collections`
- **Query Parameters**:
  - `page`: Page number
  - `perPage`: Items per page
  - `sort`: Sort fields
  - `filter`: Filter expression

### Create Collection
- **Method**: POST
- **Endpoint**: `/api/collections`
- **Body Parameters**:
  - `name` (required): Collection name
  - `type` (optional): Collection type ('base', 'auth', 'view', 'externalAuth') - defaults to 'base'
  - `schema` (required): Array of field schemas
  - `listRule` (optional): Rule for listing records
  - `viewRule` (optional): Rule for viewing records
  - `createRule` (optional): Rule for creating records
  - `updateRule` (optional): Rule for updating records
  - `deleteRule` (optional): Rule for deleting records
  - `options` (optional): Additional collection options

#### Example Collection Schema
```javascript
{
  "name": "products",
  "type": "base",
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
    }
  ],
  "indexes": [],
  "listRule": null,
  "viewRule": null,
  "createRule": null,
  "updateRule": null,
  "deleteRule": null,
  "options": {}
}
```

### View Collection
- **Method**: GET
- **Endpoint**: `/api/collections/{id}`
- **Query Parameters**:
  - `fields`: Fields to return

### Update Collection
- **Method**: PATCH
- **Endpoint**: `/api/collections/{id}`
- **Body Parameters**: Updated collection schema

### Delete Collection
- **Method**: DELETE
- **Endpoint**: `/api/collections/{id}`

## Records Management

### List Records
- **Method**: GET
- **Endpoint**: `/api/collections/{collectionIdOrName}/records`
- **Query Parameters**:
  - `page`: Page number
  - `perPage`: Items per page
  - `sort`: Sort fields
  - `filter`: Filter expression
  - `expand`: Relations to expand
  - `fields`: Fields to return

### Create Record
- **Method**: POST
- **Endpoint**: `/api/collections/{collectionIdOrName}/records`
- **Body Parameters**: Record data

### View Record
- **Method**: GET
- **Endpoint**: `/api/collections/{collectionIdOrName}/records/{id}`
- **Query Parameters**:
  - `expand`: Relations to expand
  - `fields`: Fields to return

### Update Record
- **Method**: PATCH
- **Endpoint**: `/api/collections/{collectionIdOrName}/records/{id}`
- **Body Parameters**: Updated record data

### Delete Record
- **Method**: DELETE
- **Endpoint**: `/api/collections/{collectionIdOrName}/records/{id}`

## Files Handling

### Upload File
- **Method**: POST
- **Endpoint**: `/api/collections/{collectionIdOrName}/records/{recordId}/files/{fieldName}`
- **Body**: multipart/form-data with file

### Delete File
- **Method**: DELETE
- **Endpoint**: `/api/collections/{collectionIdOrName}/records/{recordId}/files/{fieldName}/{filename}`

## Realtime Features

### Establish Realtime Connection
- **Method**: GET (WebSocket)
- **Endpoint**: `/api/realtime`

### Subscribe to Events
- Send JSON message: `{"clientAction":"subscribe","subscriptions":["collectionName"]}`

### Unsubscribe from Events
- Send JSON message: `{"clientAction":"unsubscribe","subscriptions":["collectionName"]}`

## Programmatic Database Connection

### Connecting to PocketBase Programmatically

To connect to PocketBase programmatically, you need to:

1. Install the PocketBase JavaScript SDK:
```bash
npm install pocketbase
```

2. Import and initialize the client:
```javascript
import PocketBase from 'pocketbase/cjs';

// Initialize client with your PocketBase URL
const pb = new PocketBase('http://localhost:8090');
```

3. Authenticate as an admin (if needed for operations):
```javascript
// Authenticate as admin
const authData = await pb.admins.authWithPassword('admin@example.com', 'password');

// Or authenticate as a user
const userData = await pb.collection('users').authWithPassword('user@example.com', 'password');
```

### Complete Connection Example
```javascript
import PocketBase from 'pocketbase/cjs';

async function connectToPocketBase() {
  // Initialize client
  const pb = new PocketBase('http://localhost:8090');

  // Wait for PocketBase to be ready
  try {
    await pb.send('/api/health', { method: 'GET' });
    console.log('✓ PocketBase is ready');
  } catch (error) {
    console.error('❌ PocketBase is not ready:', error.message);
    return null;
  }

  // Authenticate as admin
  try {
    const authData = await pb.admins.authWithPassword('admin@example.com', 'password');
    console.log('✓ Authenticated as admin');
    return pb;
  } catch (error) {
    console.error('❌ Authentication failed:', error.message);
    return null;
  }
}

// Usage
const pb = await connectToPocketBase();
if (pb) {
  // Perform operations with pb
  const collections = await pb.collections.getFullList();
  console.log('Collections:', collections);
}
```

## Superadmin Creation Process

### Creating a Superadmin via CLI

The most reliable way to create a superadmin account is through the PocketBase CLI inside the container:

```bash
# Execute the command inside the container
docker exec pizza_pocketbase /usr/local/bin/pocketbase superuser create admin@pizzaproject.local 'SuperSecurePassword123!'
```

### Common Errors and Solutions

1. **Authentication Error**: "Failed to authenticate"
   - **Cause**: Wrong credentials or admin account doesn't exist
   - **Solution**: Create superuser via CLI as shown above

2. **Permission Error**: "Only superusers can perform this action"
   - **Cause**: Trying to create admin without superuser privileges
   - **Solution**: Ensure you have a superuser account first

3. **Connection Error**: "Failed to connect to server"
   - **Cause**: PocketBase service not running or wrong URL
   - **Solution**: Verify the service is running and URL is correct

### Alternative Superadmin Creation via API

If you have admin access, you can create additional admins via the API:

```javascript
try {
  const adminData = await pb.admins.create({
    email: 'newadmin@example.com',
    password: 'SecurePassword123!',
    passwordConfirm: 'SecurePassword123!',
  });
  console.log('Admin created successfully:', adminData.id);
} catch (error) {
  console.error('Failed to create admin:', error.message);
}
```

## Example Collections Creation

### Creating Related Collections

Here's how to create collections with relationships, using the Pizza Project example:

#### Step 1: Create Basic Collections First

```javascript
// Create products collection
const productsSchema = {
  name: "products",
  schema: [
    {
      name: "name",
      type: "text",
      options: {
        min: null,
        max: null,
        pattern: ""
      }
    },
    {
      name: "description",
      type: "text",
      options: {
        min: null,
        max: null,
        pattern: ""
      }
    },
    {
      name: "price",
      type: "number",
      options: {
        min: null,
        max: null,
        pattern: ""
      }
    },
    {
      name: "category",
      type: "text",
      options: {
        min: null,
        max: null,
        pattern: ""
      }
    }
  ],
  indexes: [],
  listRule: "",
  viewRule: "",
  createRule: null,
  updateRule: null,
  deleteRule: null,
  options: {}
};

await pb.collections.create(productsSchema);
```

```javascript
// Create customers collection
const customersSchema = {
  name: "customers",
  schema: [
    {
      name: "firstName",
      type: "text",
      options: {
        min: null,
        max: null,
        pattern: ""
      }
    },
    {
      name: "lastName",
      type: "text",
      options: {
        min: null,
        max: null,
        pattern: ""
      }
    },
    {
      name: "email",
      type: "email",
      options: {
        exceptDomains: null,
        onlyDomains: null
      }
    },
    {
      name: "phone",
      type: "text",
      options: {
        min: null,
        max: null,
        pattern: ""
      }
    },
    {
      name: "address",
      type: "text",
      options: {
        min: null,
        max: null,
        pattern: ""
      }
    }
  ],
  indexes: [],
  listRule: "",
  viewRule: "",
  createRule: null,
  updateRule: null,
  deleteRule: null,
  options: {}
};

await pb.collections.create(customersSchema);
```

#### Step 2: Create Related Collection with Correct Collection IDs

```javascript
// Get the collection IDs for relationships
const collections = await pb.collections.getFullList();
const productCollection = collections.find(c => c.name === 'products');
const customerCollection = collections.find(c => c.name === 'customers');

// Create orders collection with relations
const ordersSchema = {
  name: "orders",
  schema: [
    {
      name: "customer",
      type: "relation",
      options: {
        collectionId: customerCollection.id,  // Use actual collection ID
        cascadeDelete: false,
        minSelect: null,
        maxSelect: 1,
        displayFields: ["firstName", "lastName"]
      }
    },
    {
      name: "product",
      type: "relation",
      options: {
        collectionId: productCollection.id,  // Use actual collection ID
        cascadeDelete: false,
        minSelect: null,
        maxSelect: 1,
        displayFields: ["name"]
      }
    },
    {
      name: "quantity",
      type: "number",
      options: {
        min: null,
        max: null,
        pattern: ""
      }
    },
    {
      name: "totalPrice",
      type: "number",
      options: {
        min: null,
        max: null,
        pattern: ""
      }
    },
    {
      name: "status",
      type: "select",
      options: {
        maxSelect: 1,
        values: [
          "pending",
          "processing",
          "shipped",
          "delivered",
          "cancelled"
        ]
      }
    }
  ],
  indexes: [],
  listRule: "",
  viewRule: "",
  createRule: null,
  updateRule: null,
  deleteRule: null,
  options: {}
};

await pb.collections.create(ordersSchema);
```

#### Step 3: Populate Collections with Test Data

```javascript
// Add products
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
  }
];

for (const product of productData) {
  await pb.collection('products').create(product);
}

// Add customers
const customerData = [
  {
    "firstName": "John",
    "lastName": "Doe",
    "email": "john.doe@example.com",
    "phone": "+1234567890",
    "address": "123 Main St, New York, NY"
  }
];

for (const customer of customerData) {
  await pb.collection('customers').create(customer);
}

// Add orders (after getting actual IDs)
const products = await pb.collection('products').getFullList();
const customers = await pb.collection('customers').getFullList();

const orderData = {
  customer: customers[0].id,  // Use actual customer ID
  product: products[0].id,    // Use actual product ID
  quantity: 1,
  totalPrice: products[0].price,
  status: 'delivered'
};

await pb.collection('orders').create(orderData);
```

### Complete Example Script for Collection Creation

```javascript
import PocketBase from 'pocketbase/cjs';

async function createPizzaCollections() {
  const pb = new PocketBase('http://localhost:8090');

  // Authenticate as admin
  await pb.admins.authWithPassword('admin@pizzaproject.local', 'SuperSecurePassword123!');

  // Create products collection
  const productsSchema = {
    name: "products",
    schema: [
      { name: "name", type: "text", options: {} },
      { name: "description", type: "text", options: {} },
      { name: "price", type: "number", options: {} },
      { name: "category", type: "text", options: {} }
    ],
    options: {}
  };

  await pb.collections.create(productsSchema);

  // Create customers collection
  const customersSchema = {
    name: "customers",
    schema: [
      { name: "firstName", type: "text", options: {} },
      { name: "lastName", type: "text", options: {} },
      { name: "email", type: "email", options: {} },
      { name: "phone", type: "text", options: {} },
      { name: "address", type: "text", options: {} }
    ],
    options: {}
  };

  await pb.collections.create(customersSchema);

  // Create orders collection with relations
  const collections = await pb.collections.getFullList();
  const productCollection = collections.find(c => c.name === 'products');
  const customerCollection = collections.find(c => c.name === 'customers');

  const ordersSchema = {
    name: "orders",
    schema: [
      {
        name: "customer",
        type: "relation",
        options: { collectionId: customerCollection.id }
      },
      {
        name: "product",
        type: "relation",
        options: { collectionId: productCollection.id }
      },
      { name: "quantity", type: "number", options: {} },
      { name: "totalPrice", type: "number", options: {} },
      {
        name: "status",
        type: "select",
        options: {
          maxSelect: 1,
          values: ["pending", "processing", "shipped", "delivered", "cancelled"]
        }
      }
    ],
    options: {}
  };

  await pb.collections.create(ordersSchema);

  console.log('✅ All collections created successfully!');
}

// Run the function
createPizzaCollections();
```### Anomaly Report: Collection Schema Definition Post-Mortem (PocketBase v0.36.x, JS SDK)

**CRITICAL THREAT IDENTIFIED:** Inconsistent schema definition property leading to silent field creation failure.

**SITUATION REPORT:** During programmatic collection creation using the `pocketbase/cjs` SDK (version `^0.26.6`) for PocketBase v0.36.x, a critical discrepancy was identified in how collection schemas are defined for *creation* versus how they are *retrieved*.

**INITIAL SYMPTOMS (Client-Side Misdirection):**
1.  **Client-Side "Success" during `create`:** Calls to `client.collections.create(schemaDef)` consistently returned a success status.
2.  **Server-Side "Failure" on Introspection:** Immediate introspection via `client.collections.getOne(collectionName)` revealed that custom fields defined within `schemaDef` were *not* present in the live collection's schema. The `liveCollection.fields.filter(f => !f.system).length` consistently returned `0`, despite the `schemaDef` containing multiple fields.

**ROOT CAUSE ANALYSIS (Protocol Mismatch):**
*   **Initial Assumption (Flawed):** It was initially assumed that the property within the collection definition containing the array of field objects should be named `schema` (e.g., `collectionObject.schema = [...]`). This was based on general API terminology and earlier (potentially outdated or platform-specific) PocketBase documentation/examples.
*   **Actual API Requirement (Critical Detail):** The `pocketbase/cjs` SDK (and underlying PocketBase v0.36.x REST API) *requires* the array of field definitions to be under the property named `fields` (e.g., `collectionObject.fields = [...]`) when performing collection *creation* (`client.collections.create()`) or *update* (`client.collections.update()`).
*   **Validation Function Discrepancy:** The internal validation function `validateLiveSchemaAgainstIntended` correctly anticipated the *retrieval* format (`liveCollection.fields`), but the *intended* schema definition was structured with `intendedSchema.schema`, causing a `TypeError: Cannot read properties of undefined (reading 'length')` at a later stage of debugging. This was a cascading failure initiated by the core definition mismatch.

**DEBUGGING CHRONOLOGY (Tactical Adjustments & Learnings):**
1.  **Authentication Failure:** Initial attempts failed due to incorrect admin credentials (`admin@example.com` vs. `admin@pizzaproject.local`). **FIX:** Updated credentials.
2.  **Syntax Error (Template Literal):** Nested backticks in a template literal for `GEMINI.md` update caused a `SyntaxError`. **FIX:** Replaced nested backticks with single quotes.
3.  **`liveCollection.schema` Undefined:** Initial validation failed because `liveCollection.schema` was `undefined`. **FIX:** Added defensive checks for `liveCollection.fields` being an array, discovering that retrieved collections use `fields` not `schema`. This introduced the core problem of client-side definition vs. server-side retrieval names.
4.  **`Field count mismatch` Persistent:** Even after defensive checks and aligning `intendedSchema.schema` against `liveCollection.fields`, the field count remained `0`.
    *   **Attempt 1: Missing Rule Properties:** Investigated if `listRule`, `viewRule`, etc., were required. **FINDING:** These were already correctly defined (empty string or `null`).
    *   **Attempt 2: Missing Top-Level Properties:** Removed `system: false` and top-level `options: {}` from collection definitions. **FINDING:** No change in field count.
    *   **Attempt 3: Two-Step Creation (Create-then-Update) & Delay:** Implemented a pattern where a minimal collection is created, then updated with the full schema, with a 500ms delay. **FINDING:** `client.collections.update()` reported success, but `getOne` still showed 0 custom fields. This was the most critical misleading success report.
    *   **Key Insight (Root Cause):** Through careful comparison with `crear-colecciones-ejemplo.js` and `create-collections-final-approach.js`, it was definitively identified that the property for defining fields must be `fields`, not `schema`, when passed to `client.collections.create()` or `client.collections.update()`.

**RESOLUTION PROTOCOL:**
1.  **Standardized Collection Definition:** All new collection definitions for creation/update operations MUST use the `fields` property to contain the array of field objects.
    *   **EXAMPLE:**
        ```javascript
        const collectionDef = {
            name: 'my_collection',
            type: 'base',
            fields: [ // <-- Use 'fields' here
                { name: 'my_field', type: 'text', required: true, options: { min: null, max: null, pattern: "" } }
            ],
            listRule: "",
            viewRule: "",
            createRule: null,
            updateRule: null,
            deleteRule: null
        };
        ```
2.  **Simplified Creation Logic:** The single-step creation process (`await client.collections.create(collectionDef);`) is sufficient and functional when the `fields` property is correctly utilized. The two-step creation (create then update) is not necessary for initial schema definition.
3.  **Consistent Validation:** Ensure validation logic (`validateLiveSchemaAgainstIntended`) compares `intendedSchema.fields` (from the corrected local definition) against `liveCollection.fields` (from API retrieval).

**PREVENTATIVE MEASURES (Avoidance of Future Casualties):**
*   **Schema Property Strictness:** Always verify the exact property name required by the PocketBase SDK/API for field definitions (`fields` vs. `schema`) in both creation/update payloads and retrieval objects.
*   **Cross-Verification with Working Examples:** Prioritize emulation of known-working internal project scripts (`crear-colecciones-ejemplo.js`, `create-collections-final-approach.js`) over external or potentially outdated documentation when encountering discrepancies.
*   **Granular Error Analysis:** Do not trust generic success messages (`status: 200`). Always follow up with direct introspection to verify the actual state of the system, especially after critical operations like schema modifications.

**AFFECTED SCRIPTS (Post-Fix):**
*   `/home/daniel/tron/programas/ProyectoPizza/BD/pkb/gestion/setup-system-knowledge.js` (Corrected and now fully functional)
*   `/home/daniel/tron/programas/ProyectoPizza/BD/pkb/gestion/delete-collections.js` (Updated to delete all custom collections, including example ones)

**SCRIPTS VALIDATED AS WORKING REFERENCES:**
*   `/home/daniel/tron/programas/ProyectoPizza/BD/pkb/gestion/crear-colecciones-ejemplo.js`
*   `/home/daniel/tron/programas/ProyectoPizza/BD/pkb/gestion/create-collections-final-approach.js`
*   `/home/daniel/tron/programas/ProyectoPizza/BD/pkb/scripts/create_admin.js`
