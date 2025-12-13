#!/bin/bash

set -e

echo "Deploying application..."

# Pull latest changes
git pull origin main

# Build and start containers
docker-compose down
docker-compose build
docker-compose up -d

echo "Deployment complete!"
echo "Frontend: http://localhost"
echo "Backend API: http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
