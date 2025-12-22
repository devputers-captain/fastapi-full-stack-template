# FastAPI Full-Stack Template

A modern, production-ready full-stack web application template built with **FastAPI** (backend) and **React + TypeScript** (frontend).

## ✨ Features

### Backend
- ⚡ **FastAPI** - Modern, fast web framework for building APIs
- 🗄️ **PostgreSQL** - Powerful, open-source relational database
- 🔐 **JWT Authentication** - Secure token-based authentication
- 📝 **SQLAlchemy ORM** - Python SQL toolkit and ORM
- 🔄 **Alembic** - Database migration tool
- ✅ **Pydantic** - Data validation using Python type annotations
- 🧪 **Pytest** - Testing framework with coverage
- 📊 **Automatic API docs** - Interactive API documentation (Swagger/ReDoc)
- 🎨 **Ruff** - Fast Python linter and formatter

### Frontend
- ⚛️ **React 18** - Modern React with hooks
- 📘 **TypeScript** - Type-safe JavaScript
- 🎯 **TanStack Router** - Type-safe routing
- 🔄 **TanStack Query** - Powerful data fetching and caching
- 🎨 **Chakra UI** - Accessible component library
- ⚡ **Vite** - Next-generation frontend tooling
- 🧪 **Playwright** - End-to-end testing
- 🎭 **Biome** - Fast linter and formatter

### DevOps
- 🐳 **Docker** - Containerization
- 🐙 **Docker Compose** - Multi-container orchestration
- 🔧 **Pre-commit hooks** - Code quality checks
- 📦 **Multi-stage builds** - Optimized Docker images

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Git

### Setup

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd fastapi-full-stack-template
```

2. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. **Build the application**
```bash
docker compose up -d --build
```

OR

3. **Start the application**
```bash
docker-compose up -d
```

4. **Access the application**
- Frontend: http://localhost
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Alternative API docs: http://localhost:8000/redoc

### Default Credentials
- Email: `admin@example.com`
- Password: `changethis`

**⚠️ Change these in production!**

## 📁 Project Structure

```
fastapi-full-stack-template/
├── backend/              # FastAPI backend application
│   ├── app/
│   │   ├── alembic/     # Database migrations
│   │   ├── api/         # API routes and endpoints
│   │   ├── core/        # Core configuration
│   │   ├── models/      # Database models
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── repositories/# DB access helpers
│   │   ├── services/    # Business logic
│   │   ├── scripts/     # Python utility scripts (prestart, seed)
│   │   └── main.py      # FastAPI app
│   ├── tests/           # Backend tests
│   ├── scripts/         # Shell helpers (prestart, test, lint)
│   └── Dockerfile       # Backend container
│
├── frontend/            # React frontend application
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── hooks/       # Custom hooks
│   │   ├── routes/      # Page routes
│   │   └── main.tsx     # App entry point
│   ├── tests/           # E2E tests
│   └── Dockerfile       # Frontend container
│
├── docker-compose.yml   # Docker orchestration
├── .env.example         # Environment template
└── README.md           # This file
```

## 🛠️ Development

### Backend Development

```bash
cd backend

# Install dependencies
pip install -e ".[dev]"

# Run database migrations
alembic upgrade head

# Start development server
uvicorn app.main:app --reload

# Run tests
bash scripts/test.sh

# Format code
bash scripts/format.sh

# Lint code
bash scripts/lint.sh
```

### Frontend Development

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Run tests
npm run test

# Format code
npm run format
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest --cov=app
```

### Frontend Tests
```bash
cd frontend
npm run test
```

## 📚 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

## 🔒 Security Features

- JWT token-based authentication
- Password hashing with bcrypt
- CORS middleware configuration
- SQL injection protection via SQLAlchemy ORM
- Environment-based secrets management
- HTTP-only cookies support

## 🚢 Deployment

### Docker Deployment

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Production Considerations

1. **Change default credentials** in `.env`
2. **Set strong SECRET_KEY** for JWT tokens
3. **Configure CORS** origins properly
4. **Set up SSL/TLS** certificates
5. **Use production database** (not SQLite)
6. **Configure email** for notifications
7. **Set up monitoring** and logging
8. **Enable rate limiting**
9. **Regular backups** of database

## 📖 Documentation

- [Backend Documentation](./backend/README.md)
- [Frontend Documentation](./frontend/README.md)
- [Project Structure](./PROJECT_STRUCTURE.md)
