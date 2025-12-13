#!/bin/bash

set -e

echo "Building Docker images..."

# Build backend image
echo "Building backend..."
docker-compose build backend

# Build frontend image
echo "Building frontend..."
docker-compose build frontend

echo "Build complete!"
