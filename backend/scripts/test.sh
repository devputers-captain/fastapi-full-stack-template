#!/bin/bash

set -e
set -x

# Run tests with coverage
pytest --cov=app --cov-report=term-missing --cov-report=html tests/
