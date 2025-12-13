#!/bin/bash

set -e
set -x

# Run linters
ruff check .
mypy app
