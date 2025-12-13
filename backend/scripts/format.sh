#!/bin/bash

set -e
set -x

# Format code
ruff check --fix .
ruff format .
