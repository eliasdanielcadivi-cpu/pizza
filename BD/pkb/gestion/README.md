# PocketBase Example Collections Setup

This script creates example collections and populates them with test data for the Pizza Project's PocketBase instance.

## Collections Created

1. **products** - Stores product information (pizza, salads, drinks, etc.)
2. **customers** - Stores customer information
3. **orders** - Stores order information linking customers and products

## Running the Script

To run this script, you need to have Node.js installed on your system:

```bash
# Navigate to the gestion directory
cd /home/daniel/tron/programas/ProyectoPizza/BD/pkb/gestion

# Install dependencies
npm install pocketbase

# Run the script
node crear-colecciones-ejemplo.js
```

## What the Script Does

1. Connects to the existing PocketBase instance at `http://localhost:8090`
2. Attempts to authenticate with common admin credentials
3. If authentication fails, creates a new admin account
4. Creates the three example collections (products, customers, orders)
5. Populates each collection with realistic test data
6. Creates relationships between the collections

## Accessing the Data

Once the script completes successfully, you can access your PocketBase admin panel at:
- **URL**: http://localhost:8090/_/
- **Default Admin Email**: admin@pizzaproject.local
- **Default Admin Password**: SuperSecurePassword123!

## Troubleshooting

If you encounter authentication issues:
1. Make sure the PocketBase container is running
2. Check that port 8090 is accessible
3. Verify that you have admin access to the PocketBase instance

If collections already exist, the script will skip creation and only report existing collections.