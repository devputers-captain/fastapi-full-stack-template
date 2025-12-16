# FastAPI Backend

Backend API for the Full-Stack FastAPI Template.

## Features

- **FastAPI** framework for high-performance APIs
- **SQLAlchemy** ORM with PostgreSQL
- **Alembic** for database migrations
- **JWT** authentication
- **Pydantic** for data validation
- **Automatic API documentation** (Swagger/ReDoc)
- **CORS** middleware
- **Security** best practices

## Setup

### Requirements

- Python 3.11+
- PostgreSQL

### Installation

```bash
# Install dependencies
pip install -e ".[dev]"

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration

# Run database migrations
alembic upgrade head

# Create initial data
python app/scripts/initial_data.py
```

### Running

```bash
# Development mode with auto-reload
uvicorn app.main:app --reload

# Production mode
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Testing

```bash
# Run tests
bash scripts/test.sh

# Run tests with coverage
pytest --cov=app --cov-report=html
```

### Linting & Formatting

```bash
# Run linters
bash scripts/lint.sh

# Format code
bash scripts/format.sh
```

## Project Structure

```
backend/
# ── app/
#   ├── alembic/          # Database migrations
#   ├── api/              # API routes
#   │   ├── routes/       # Route handlers
#   │   ├── deps.py       # Dependencies
#   │   └── main.py       # API router
#   ├── core/             # Core configuration
#   │   ├── config.py     # Settings
#   │   ├── db.py         # Database setup
#   │   └── security.py   # Security utilities
#   ├── models/           # SQLAlchemy models
#   ├── schemas/          # Pydantic schemas
#   ├── repositories/     # DB access helpers
#   ├── services/         # Business logic
#   ├── scripts/          # Python utility scripts
#   ├── utils.py          # Utility functions
#   └── main.py           # FastAPI app
├── tests/                # Test suite
├── scripts/              # Utility scripts
├── Dockerfile            # Docker image
└── pyproject.toml        # Python dependencies
```

## API Documentation

Once the server is running, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

## Environment Variables

See `.env.example` for all available environment variables.

Key variables:
- `POSTGRES_SERVER`: Database host
- `POSTGRES_USER`: Database user
- `POSTGRES_PASSWORD`: Database password
- `POSTGRES_DB`: Database name
- `SECRET_KEY`: Secret key for JWT tokens
- `FIRST_SUPERUSER`: Initial admin email
- `FIRST_SUPERUSER_PASSWORD`: Initial admin password
