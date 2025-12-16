#!/bin/bash

# Let the DB start
python app/scripts/backend_pre_start.py

# Run migrations
alembic upgrade head

# Create initial data
python app/scripts/initial_data.py

# Start application
exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
