#!/bin/bash

set -e  # Exit on any error

echo "🚀 Starting PocketBase initialization..."

# Check if pb_data directory exists, if not create it
if [ ! -d "/pb_data" ]; then
    echo "📁 Creating pb_data directory..."
    mkdir -p /pb_data
fi

# Check if collections exist (indication that PocketBase has been initialized)
if [ ! -f "/pb_data/data.db" ]; then
    echo "📦 Fresh installation detected, initializing PocketBase..."

    # Initialize PocketBase with default settings
    /pocketbase/pocketbase migrate up --dir=/pb_data

    echo "✅ Database migrated successfully"
else
    echo "💾 Existing installation detected, skipping migration"
fi

# Start PocketBase in the background
echo "🏃 Starting PocketBase server..."
/pocketbase/pocketbase serve --http=0.0.0.0:8090 --dir=/pb_data &

# Store the PID of the PocketBase process
PB_PID=$!

# Wait a moment for the server to start
sleep 3

# Check if PocketBase is running
if kill -0 $PB_PID 2>/dev/null; then
    echo "✅ PocketBase server is running with PID $PB_PID"
else
    echo "❌ Failed to start PocketBase server"
    exit 1
fi

# Wait for PocketBase to be fully ready and create the admin account
echo "🔐 Checking for admin account and creating if needed..."

# Wait for the server to be fully ready (retry mechanism)
MAX_WAIT=30
COUNT=0
until curl -f -s http://localhost:8090/api/health > /dev/null || [ $COUNT -ge $MAX_WAIT ]
do
    sleep 2
    COUNT=$((COUNT + 1))
    echo "⏳ Waiting for PocketBase to be ready... ($COUNT/$MAX_WAIT)"
done

if [ $COUNT -ge $MAX_WAIT ]; then
    echo "❌ Timeout waiting for PocketBase to be ready"
    exit 1
fi

echo "✅ PocketBase is ready, checking admin account..."

# Check if admin exists and create if needed using the Node.js script
if [ -f "/scripts/create_admin.js" ]; then
    # Install pocketbase package if needed
    if ! node -e "require('pocketbase/cjs')" 2>/dev/null; then
        echo "📦 Installing pocketbase package..."
        npm install pocketbase
    fi

    # Run the admin creation script
    node /scripts/create_admin.js
else
    echo "⚠️  Admin creation script not found, skipping admin creation"
fi

# Wait a bit more for admin to be fully ready
sleep 5

# Populate with example data
echo "📊 Populating example data..."
if [ -f "/scripts/populate-example-data.js" ]; then
    # Run the example data population script
    node /scripts/populate-example-data.js
else
    echo "⚠️  Example data script not found, skipping data population"
fi

# Keep the container running
echo "🎉 Initialization complete! Keeping container running..."
wait $PB_PID