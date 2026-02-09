# PocketBase Authentication Methods

## Table of Contents
1. [Admin Authentication](#admin-authentication)
2. [User Authentication](#user-authentication)
3. [OAuth2 Integration](#oauth2-integration)
4. [Token Management](#token-management)
5. [Best Practices](#best-practices)
6. [Common Errors and Solutions](#common-errors-and-solutions)
7. [Fail-Safe Superadmin Creation](#fail-safe-superadmin-creation)

## Admin Authentication

### Password-Based Authentication

The most common method for authenticating as an admin is using email and password. This grants full access to the system.

#### JavaScript SDK
```javascript
import PocketBase from 'pocketbase';

const pb = new PocketBase('http://127.0.0.1:8090');

// Authenticate as admin
const authData = await pb.admins.authWithPassword('admin@example.com', 'securePassword');

// Access auth data
console.log(pb.authStore.isValid);  // true if authenticated
console.log(pb.authStore.token);    // JWT token
console.log(pb.authStore.model.id); // Admin ID

// Logout
pb.authStore.clear();
```

#### Dart SDK
```dart
import 'package:pocketbase/pocketbase.dart';

final pb = PocketBase('http://127.0.0.1:8090');

// Authenticate as admin
final authData = await pb.admins.authWithPassword('admin@example.com', 'securePassword');

// Access auth data
print(pb.authStore.isValid);  // true if authenticated
print(pb.authStore.token);    // JWT token
print(pb.authStore.model.id); // Admin ID

// Logout
pb.authStore.clear();
```

#### Direct API Call
```bash
curl -X POST http://localhost:8090/api/admins/auth-with-password \
  -H "Content-Type: application/json" \
  -d '{
    "identity": "admin@example.com",
    "password": "securePassword"
  }'
```

## User Authentication

### Password-Based Authentication

Authenticate regular users with their username/email and password.

#### JavaScript SDK
```javascript
import PocketBase from 'pocketbase';

const pb = new PocketBase('http://127.0.0.1:8090');

// Authenticate as user in 'users' collection
const authData = await pb.collection('users').authWithPassword('username_or_email', 'password');

// Access auth data
console.log(pb.authStore.isValid);
console.log(pb.authStore.token);
console.log(pb.authStore.model.id);

// Logout
pb.authStore.clear();
```

#### Direct API Call
```bash
curl -X POST http://localhost:8090/api/collections/users/auth-with-password \
  -H "Content-Type: application/json" \
  -d '{
    "identity": "username_or_email",
    "password": "password"
  }'
```

## OAuth2 Integration

PocketBase supports OAuth2 authentication with popular providers like Google, GitHub, Microsoft, etc.

### All-in-One Method (Recommended)

This method handles everything within a single call without custom redirects.

#### JavaScript SDK
```javascript
// This opens a popup window with the OAuth2 provider page
const authData = await pb.collection('users').authWithOAuth2({ provider: 'google' });

// The popup will close automatically after authentication
console.log(pb.authStore.isValid);
console.log(pb.authStore.model.id);
```

### Manual Code Exchange Method

For more control over the OAuth2 flow, you can handle the code exchange manually.

#### Step 1: Get OAuth2 Links
```javascript
// Get available OAuth2 providers
const authMethods = await pb.collection('users').listAuthMethods();

// Get the auth URL for a specific provider
const provider = authMethods.authProviders.find(p => p.name === 'google');
console.log(provider.authUrl); // URL to redirect user to
```

#### Step 2: Handle Redirect and Exchange Code
```javascript
// After user returns from OAuth2 provider
const authData = await pb.collection('users').authWithOAuth2Code(
    'google',           // provider name
    'AUTH_CODE',        // code from URL query params
    'CODE_VERIFIER',    // code verifier from initial request
    'REDIRECT_URI',     // redirect URI used initially,
    {                   // optional user data
        emailVisibility: false,
    }
);
```

## Token Management

### JWT Tokens

PocketBase uses JWT tokens for authentication. Each authentication call returns a token that should be included in the `Authorization` header for subsequent requests:

```
Authorization: Bearer YOUR_JWT_TOKEN
```

### Token Refresh

Admin tokens can be refreshed without re-authenticating:

#### JavaScript SDK
```javascript
// Refresh the current admin token
const newAuthData = await pb.admins.authRefresh();

// The authStore is automatically updated
console.log(pb.authStore.token); // New token
```

#### Direct API Call
```bash
curl -X POST http://localhost:8090/api/admins/auth-refresh \
  -H "Authorization: Bearer EXISTING_TOKEN"
```

### Password Reset Flow

#### Request Password Reset
```javascript
// Send password reset email
await pb.admins.requestPasswordReset('admin@example.com');
```

#### Confirm Password Reset
```javascript
// Change password using reset token
await pb.admins.confirmPasswordReset('RESET_TOKEN', 'newPassword', 'newPassword');
```

## Best Practices

### 1. Secure Admin Credentials
- Use strong passwords for admin accounts
- Store admin credentials securely (preferably in environment variables)
- Regularly rotate admin passwords

### 2. Token Security
- Never expose JWT tokens in client-side code unnecessarily
- Implement proper token expiration handling
- Use HTTPS in production environments

### 3. Fail-Safe Authentication Setup
- Always create an initial admin account during setup
- Implement retry mechanisms for authentication in scripts
- Have backup admin accounts for emergency access

### 4. OAuth2 Security
- Register proper redirect URLs with OAuth2 providers
- Validate state parameters to prevent CSRF attacks
- Use PKCE (Proof Key for Code Exchange) when possible

### 5. Session Management
- Implement proper logout functionality
- Monitor active sessions if needed
- Consider implementing session timeouts for sensitive operations

### 6. Error Handling
- Handle authentication failures gracefully
- Implement appropriate error messages without revealing sensitive information
- Log authentication attempts for security monitoring

## Common Errors and Solutions

### 1. Authentication Failure
- **Error**: "Failed to authenticate"
- **Cause**: Wrong credentials or admin account doesn't exist
- **Solution**: Create superuser via CLI: 
  ```bash
  docker exec pizza_pocketbase /usr/local/bin/pocketbase superuser create admin@pizzaproject.local 'SuperSecurePassword123!'
  ```

### 2. Permission Denied
- **Error**: "Only superusers can perform this action"
- **Cause**: Trying to perform admin operations without superuser privileges
- **Solution**: Ensure you have a superuser account first

### 3. Connection Issues
- **Error**: "Failed to connect to server"
- **Cause**: PocketBase service not running or wrong URL
- **Solution**: Verify the service is running and URL is correct

### 4. Collection Creation Issues
- **Error**: "Collection already exists" or permission errors
- **Cause**: Collections already exist or insufficient privileges
- **Solution**: Check if collections exist before creating, use superuser account

### 5. Relation Field Issues
- **Error**: "Invalid collection ID" when creating relations
- **Cause**: Using incorrect collection IDs for relation fields
- **Solution**: Get actual collection IDs before creating related collections

## Fail-Safe Superadmin Creation

For automated deployments, here's a recommended approach to ensure a superadmin account exists:

### Method 1: CLI Approach (Recommended)
The most reliable method is to create the superadmin via the CLI inside the container:

```bash
# Execute the command inside the container
docker exec pizza_pocketbase /usr/local/bin/pocketbase superuser create admin@pizzaproject.local 'SuperSecurePassword123!'
```

### Method 2: Programmatic Approach
If you already have admin access, you can create additional admins via the API:

```javascript
const PocketBase = require('pocketbase/cjs');

async function ensureSuperAdmin() {
    const pb = new PocketBase('http://localhost:8090');
    
    try {
        // Try to authenticate with existing admin credentials
        await pb.admins.authWithPassword('admin@pizzaproject.local', 'SuperSecurePassword123!');
        console.log('Admin already exists and authenticated');
    } catch (error) {
        console.log('Authentication failed:', error.message);
        // Note: Creating admin without superuser privileges requires existing admin access
        // If no admin exists, use the CLI method above
    }
}

// Run the function
ensureSuperAdmin();
```

### Method 3: Complete Setup Script
Here's a complete script that handles the entire setup process:

```javascript
const PocketBase = require('pocketbase/cjs');

async function completeSetup() {
    const pb = new PocketBase('http://localhost:8090');
    
    // Wait for PocketBase to be ready
    await waitForPocketBase(pb);
    
    // Authenticate as admin
    try {
        await pb.admins.authWithPassword('admin@pizzaproject.local', 'SuperSecurePassword123!');
        console.log('✓ Authenticated as admin');
    } catch (error) {
        console.log('⚠ Admin authentication failed. Create superuser via CLI first.');
        console.log('Run: docker exec pizza_pocketbase /usr/local/bin/pocketbase superuser create admin@pizzaproject.local \'SuperSecurePassword123!\'');
        return;
    }
    
    // Create collections if they don't exist
    await createCollections(pb);
    
    // Add test data
    await addTestData(pb);
    
    console.log('✅ Complete setup finished successfully');
}

async function waitForPocketBase(pb) {
    for (let i = 0; i < 30; i++) {
        try {
            await pb.send('/api/health', { method: 'GET' });
            console.log('✓ PocketBase is ready');
            return;
        } catch (error) {
            console.log(`⏳ Waiting for PocketBase... (${i + 1}/30)`);
            await new Promise(resolve => setTimeout(resolve, 2000));
        }
    }
    throw new Error('PocketBase did not become ready');
}

async function createCollections(pb) {
    // Check if collections already exist
    const collections = await pb.collections.getFullList();
    const collectionNames = collections.map(c => c.name);
    
    if (collectionNames.includes('products')) {
        console.log('ℹ Products collection already exists');
    } else {
        // Create products collection
        await pb.collections.create({
            name: 'products',
            schema: [
                { name: 'name', type: 'text', options: {} },
                { name: 'price', type: 'number', options: {} },
                { name: 'category', type: 'text', options: {} }
            ],
            options: {}
        });
        console.log('✓ Products collection created');
    }
    
    // Similar checks for other collections...
}

async function addTestData(pb) {
    // Add test data to collections
    // Implementation depends on your specific needs
}

// Run the complete setup
completeSetup();
```

This approach ensures that a superadmin account exists while handling common errors and providing fallback options.### Anomaly Report: Authentication Credential Mismatch

**CRITICAL THREAT IDENTIFIED:** Incorrect authentication credentials leading to programmatic access failure.

**SITUATION REPORT:** During initial programmatic access attempts to PocketBase v0.36.x using the `pocketbase/cjs` SDK, authentication as an administrator failed consistently with a `400 Bad Request` status and the message "Failed to authenticate." This occurred despite using what were believed to be standard default credentials.

**ROOT CAUSE ANALYSIS (Credential Discrepancy):**
*   **Initial Assumption (Flawed):** Standard default PocketBase admin credentials (`admin@example.com`, `1234567890`) were assumed to be active.
*   **Actual Configuration (Project-Specific):** The project's existing setup, as revealed by inspecting `pkb/scripts/create_admin.js` and `pkb/Leeme.md`, defined a specific superuser account:
    *   **Email:** `admin@pizzaproject.local`
    *   **Password:** `SuperSecurePassword123!`

**DEBUGGING CHRONOLOGY (Tactical Adjustments & Learnings):**
1.  **Authentication Failure:** Script failed with "Failed to authenticate."
2.  **PocketBase Health Check:** Verified PocketBase server was running and accessible (`curl http://127.0.0.1:8090/api/health` returned healthy status). This ruled out server connectivity issues.
3.  **Credential Inspection:** Reviewed `pkb/scripts/create_admin.js` to discover the correct, project-specific admin credentials.

**RESOLUTION PROTOCOL:**
1.  **Update Script Credentials:** Modified `setup-system-knowledge.js` to use the correct `ADMIN_EMAIL` (`admin@pizzaproject.local`) and `ADMIN_PASSWORD` (`SuperSecurePassword123!`).
    *   **EXAMPLE (JavaScript):**
        ```javascript
        const ADMIN_EMAIL = 'admin@pizzaproject.local';
        const ADMIN_PASSWORD = 'SuperSecurePassword123!';
        ```
2.  **Prioritize Project-Specific Documentation:** Always consult internal project documentation (`pkb/Leeme.md`) and reference scripts (`pkb/scripts/create_admin.js`) for system-specific configurations before assuming generic defaults.

**PREVENTATIVE MEASURES (Avoidance of Future Casualties):**
*   **Centralized Credential Management:** For development and production, utilize environment variables or secure configuration management systems for sensitive credentials. Avoid hardcoding.
*   **Project-Specific Defaults:** Document any non-standard default credentials clearly in project `README` or dedicated authentication guides.
*   **Early Verification:** Include explicit checks for successful authentication at the beginning of any script requiring API access.

**AFFECTED SCRIPTS (Post-Fix):**
*   `/home/daniel/tron/programas/ProyectoPizza/BD/pkb/gestion/setup-system-knowledge.js` (Corrected with proper credentials)

**SCRIPTS VALIDATED AS WORKING REFERENCES:**
*   `/home/daniel/tron/programas/ProyectoPizza/BD/pkb/scripts/create_admin.js`
