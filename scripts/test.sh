#!/bin/bash

set -e

echo "Running tests..."

# Backend tests
echo "Running backend tests..."
cd backend
bash scripts/test.sh
cd ..

# Frontend tests
echo "Running frontend tests..."
cd frontend
npm run test
cd ..

echo "All tests passed!"
