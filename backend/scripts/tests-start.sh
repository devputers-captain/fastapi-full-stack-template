#!/bin/bash

# Let the DB start
python app/tests_pre_start.py

# Run migrations
alembic upgrade head

# Run tests
bash scripts/test.sh
