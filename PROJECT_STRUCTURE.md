# Full-Stack FastAPI Template - Project Structure

```
fastapi-full-stack-template/
│
├── backend/ ──────────────────────────────────► Backend FastAPI application
│   │
│   ├── app/ ──────────────────────────────────► Main application package
│   │   ├── __init__.py ───────────────────────► Package initializer
│   │   │
│   │   ├── alembic/ ──────────────────────────► Database migrations
│   │   │   ├── versions/ ─────────────────────► Migration version files
│   │   │   ├── env.py ────────────────────────► Alembic environment config
│   │   │   ├── script.py.mako ────────────────► Migration template
│   │   │   └── README ────────────────────────► Alembic documentation
│   │   │
│   │   ├── api/ ──────────────────────────────► API endpoints and routes
│   │   │   ├── __init__.py ───────────────────► API package initializer
│   │   │   ├── main.py ───────────────────────► Main API router setup
│   │   │   ├── deps.py ───────────────────────► Dependency injection functions
│   │   │   └── routes/ ───────────────────────► API route modules
│   │   │       ├── __init__.py ───────────────► Routes package init
│   │   │       ├── login.py ──────────────────► Authentication endpoints
│   │   │       ├── users.py ──────────────────► User management endpoints
│   │   │       ├── items.py ──────────────────► Item endpoints
│   │   │       └── utils.py ──────────────────► Utility endpoints
│   │   │
│   │   ├── core/ ─────────────────────────────► Core application configuration
│   │   │   ├── __init__.py ───────────────────► Core package init
│   │   │   ├── config.py ─────────────────────► Settings and configuration
│   │   │   ├── db.py ─────────────────────────► Database connection setup
│   │   │   └── security.py ───────────────────► Security utilities (JWT, hashing)
│   │   │
│   │   ├── models/ ───────────────────────────► SQLAlchemy models
│   │   ├── schemas/ ──────────────────────────► Pydantic schemas
│   │   ├── repositories/ ─────────────────────► Database access helpers
│   │   ├── services/ ─────────────────────────► Business logic/services
│   │   ├── scripts/ ──────────────────────────► Python utility scripts
│   │   │   ├── backend_pre_start.py ──────────► Pre-start health checks
│   │   │   ├── tests_pre_start.py ────────────► Pre-test setup
│   │   │   └── initial_data.py ───────────────► Initial database seeding
│   │   ├── utils.py ──────────────────────────► Utility functions
│   │   └── main.py ───────────────────────────► Application entry point
│   │
│   ├── tests/ ────────────────────────────────► Backend test suite
│   │   ├── __init__.py ───────────────────────► Tests package init
│   │   ├── conftest.py ───────────────────────► Pytest configuration and fixtures
│   │   └── api/
│   │       └── routes/
│   │           └── test_login.py ─────────────► Authentication tests
│   │
│   ├── scripts/ ──────────────────────────────► Backend utility scripts
│   │   ├── prestart.sh ───────────────────────► Pre-start initialization script
│   │   ├── test.sh ───────────────────────────► Run test suite
│   │   ├── tests-start.sh ────────────────────► Start test environment
│   │   ├── lint.sh ───────────────────────────► Run linters
│   │   └── format.sh ─────────────────────────► Format code
│   │
│   ├── Dockerfile ────────────────────────────► Backend Docker image definition
│   ├── .dockerignore ─────────────────────────► Docker ignore patterns
│   ├── pyproject.toml ────────────────────────► Python project config (uv/rye)
│   ├── uv.lock ───────────────────────────────► Python dependency lock file
│   ├── alembic.ini ───────────────────────────► Alembic configuration
│   ├── .gitignore ────────────────────────────► Backend git ignore rules
│   └── README.md ─────────────────────────────► Backend documentation
│
├── frontend/ ─────────────────────────────────► Frontend React application
│   │
│   ├── src/ ──────────────────────────────────► Frontend source code
│   │   │
│   │   ├── client/ ───────────────────────────► Auto-generated API client
│   │   │   ├── core/ ─────────────────────────► Client core utilities
│   │   │   │   ├── ApiError.ts ───────────────► Error handling
│   │   │   │   ├── ApiRequestOptions.ts ──────► Request configuration
│   │   │   │   ├── ApiResult.ts ──────────────► Response types
│   │   │   │   ├── CancelablePromise.ts ──────► Cancelable requests
│   │   │   │   ├── OpenAPI.ts ────────────────► OpenAPI client config
│   │   │   │   └── request.ts ────────────────► HTTP request handler
│   │   │   ├── index.ts ──────────────────────► Client exports
│   │   │   ├── schemas.gen.ts ────────────────► Generated schemas
│   │   │   ├── sdk.gen.ts ────────────────────► Generated SDK methods
│   │   │   └── types.gen.ts ──────────────────► Generated TypeScript types
│   │   │
│   │   ├── components/ ───────────────────────► React components
│   │   │   │
│   │   │   ├── Common/ ───────────────────────► Shared common components
│   │   │   │   ├── Navbar.tsx ────────────────► Top navigation bar
│   │   │   │   ├── Sidebar.tsx ───────────────► Side navigation panel
│   │   │   │   ├── SidebarItems.tsx ──────────► Sidebar menu items
│   │   │   │   ├── UserMenu.tsx ──────────────► User dropdown menu
│   │   │   │   ├── NotFound.tsx ──────────────► 404 error page
│   │   │   │   ├── ItemActionsMenu.tsx ───────► Item action buttons
│   │   │   │   └── UserActionsMenu.tsx ───────► User action buttons
│   │   │   │
│   │   │   ├── Admin/ ────────────────────────► Admin management components
│   │   │   │   ├── AddUser.tsx ───────────────► Create new user form
│   │   │   │   ├── EditUser.tsx ──────────────► Edit user form
│   │   │   │   └── DeleteUser.tsx ────────────► Delete user confirmation
│   │   │   │
│   │   │   ├── Items/ ────────────────────────► Item management components
│   │   │   │   ├── AddItem.tsx ───────────────► Create item form
│   │   │   │   ├── EditItem.tsx ──────────────► Edit item form
│   │   │   │   └── DeleteItem.tsx ────────────► Delete item confirmation
│   │   │   │
│   │   │   ├── UserSettings/ ─────────────────► User settings components
│   │   │   │   ├── UserInformation.tsx ───────► Profile information form
│   │   │   │   ├── ChangePassword.tsx ────────► Password change form
│   │   │   │   ├── Appearance.tsx ────────────► Theme/appearance settings
│   │   │   │   ├── DeleteAccount.tsx ─────────► Account deletion
│   │   │   │   └── DeleteConfirmation.tsx ────► Delete confirmation modal
│   │   │   │
│   │   │   ├── Pending/ ──────────────────────► Loading/pending states
│   │   │   │   ├── PendingItems.tsx ──────────► Items loading skeleton
│   │   │   │   └── PendingUsers.tsx ──────────► Users loading skeleton
│   │   │   │
│   │   │   └── ui/ ───────────────────────────► Reusable UI components
│   │   │       ├── button.tsx ────────────────► Button component
│   │   │       ├── checkbox.tsx ──────────────► Checkbox component
│   │   │       ├── input-group.tsx ───────────► Input group wrapper
│   │   │       ├── password-input.tsx ────────► Password input field
│   │   │       ├── dialog.tsx ────────────────► Modal dialog component
│   │   │       ├── drawer.tsx ────────────────► Side drawer component
│   │   │       ├── menu.tsx ──────────────────► Menu/dropdown component
│   │   │       ├── pagination.tsx ────────────► Pagination component
│   │   │       ├── toaster.tsx ───────────────► Toast notifications
│   │   │       ├── provider.tsx ──────────────► UI provider wrapper
│   │   │       ├── color-mode.tsx ────────────► Dark mode toggle
│   │   │       ├── link-button.tsx ───────────► Link button component
│   │   │       ├── close-button.tsx ──────────► Close button component
│   │   │       ├── field.tsx ─────────────────► Form field wrapper
│   │   │       ├── radio.tsx ─────────────────► Radio button component
│   │   │       └── skeleton.tsx ──────────────► Loading skeleton
│   │   │
│   │   ├── routes/ ───────────────────────────► TanStack Router routes
│   │   │   ├── __root.tsx ────────────────────► Root layout component
│   │   │   ├── _layout.tsx ───────────────────► Protected layout wrapper
│   │   │   ├── _layout/ ──────────────────────► Protected route pages
│   │   │   │   ├── index.tsx ─────────────────► Dashboard/home page
│   │   │   │   ├── items.tsx ─────────────────► Items list page
│   │   │   │   ├── admin.tsx ─────────────────► Admin panel page
│   │   │   │   └── settings.tsx ──────────────► User settings page
│   │   │   ├── login.tsx ─────────────────────► Login page
│   │   │   ├── signup.tsx ────────────────────► User registration page
│   │   │   ├── recover-password.tsx ──────────► Password recovery page
│   │   │   └── reset-password.tsx ────────────► Password reset page
│   │   │
│   │   ├── hooks/ ────────────────────────────► Custom React hooks
│   │   │   ├── useAuth.ts ────────────────────► Authentication hook
│   │   │   └── useCustomToast.ts ─────────────► Toast notification hook
│   │   │
│   │   ├── theme/ ────────────────────────────► Theme customization
│   │   │   └── button.recipe.ts ──────────────► Button theme recipe
│   │   │
│   │   ├── main.tsx ──────────────────────────► Application entry point
│   │   ├── theme.tsx ─────────────────────────► Theme configuration
│   │   ├── utils.ts ──────────────────────────► Utility functions
│   │   ├── routeTree.gen.ts ──────────────────► Generated route tree
│   │   └── vite-env.d.ts ─────────────────────► Vite TypeScript declarations
│   │
│   ├── tests/ ────────────────────────────────► E2E tests (Playwright)
│   │   ├── utils/ ────────────────────────────► Test utilities
│   │   │   ├── user.ts ────────────────────────► User test helpers
│   │   │   ├── random.ts ─────────────────────► Random data generators
│   │   │   ├── mailcatcher.ts ────────────────► Email testing utility
│   │   │   └── privateApi.ts ─────────────────► Private API helpers
│   │   ├── auth.setup.ts ─────────────────────► Auth setup for tests
│   │   ├── config.ts ─────────────────────────► Test configuration
│   │   ├── login.spec.ts ─────────────────────► Login flow tests
│   │   ├── sign-up.spec.ts ───────────────────► Registration tests
│   │   ├── reset-password.spec.ts ────────────► Password reset tests
│   │   └── user-settings.spec.ts ─────────────► Settings page tests
│   │
│   ├── public/ ───────────────────────────────► Static public assets
│   │   └── assets/ ───────────────────────────► Asset files
│   │       └── images/ ───────────────────────► Image files
│   │           ├── favicon.png ────────────────► Site favicon
│   │           └── fastapi-logo.svg ───────────► FastAPI logo
│   │
│   ├── Dockerfile ────────────────────────────► Frontend Docker image
│   ├── Dockerfile.playwright ─────────────────► Playwright test Docker image
│   ├── .dockerignore ─────────────────────────► Docker ignore patterns
│   ├── package.json ──────────────────────────► npm dependencies
│   ├── package-lock.json ─────────────────────► npm lock file
│   ├── vite.config.ts ────────────────────────► Vite build configuration
│   ├── tsconfig.json ─────────────────────────► TypeScript configuration
│   ├── tsconfig.build.json ───────────────────► Build TypeScript config
│   ├── tsconfig.node.json ────────────────────► Node TypeScript config
│   ├── biome.json ────────────────────────────► Biome linter config
│   ├── playwright.config.ts ──────────────────► Playwright test config
│   ├── openapi-ts.config.ts ──────────────────► OpenAPI generator config
│   ├── index.html ────────────────────────────► HTML entry point
│   ├── nginx.conf ────────────────────────────► Nginx server configuration
│   ├── nginx-backend-not-found.conf ──────────► Nginx error handling
│   ├── .nvmrc ────────────────────────────────► Node version specification
│   ├── .env ──────────────────────────────────► Frontend environment variables
│   ├── .gitignore ────────────────────────────► Frontend git ignore rules
│   └── README.md ─────────────────────────────► Frontend documentation
│
├── scripts/ ──────────────────────────────────► Project-wide scripts
│   ├── build.sh ──────────────────────────────► Build Docker images
│   ├── build-push.sh ─────────────────────────► Build and push to registry
│   ├── deploy.sh ─────────────────────────────► Deploy to server
│   ├── generate-client.sh ────────────────────► Generate frontend API client
│   ├── test.sh ───────────────────────────────► Run all tests
│   └── test-local.sh ─────────────────────────► Run tests locally
│
├── .github/ ──────────────────────────────────► GitHub configuration
│   ├── workflows/ ────────────────────────────► GitHub Actions workflows
│   │   ├── deploy-production.yml ─────────────► Production deployment
│   │   ├── deploy-staging.yml ────────────────► Staging deployment
│   │   ├── test-backend.yml ──────────────────► Backend CI tests
│   │   ├── lint-backend.yml ──────────────────► Backend linting
│   │   ├── playwright.yml ────────────────────► E2E tests
│   │   ├── generate-client.yml ───────────────► Auto-generate client
│   │   ├── test-docker-compose.yml ───────────► Docker compose tests
│   │   ├── latest-changes.yml ────────────────► Changelog generator
│   │   ├── issue-manager.yml ─────────────────► Issue automation
│   │   ├── labeler.yml ───────────────────────► Auto-labeling
│   │   ├── add-to-project.yml ────────────────► Project board automation
│   │   ├── detect-conflicts.yml ──────────────► Conflict detection
│   │   └── smokeshow.yml ─────────────────────► Coverage reports
│   │
│   ├── ISSUE_TEMPLATE/ ───────────────────────► Issue templates
│   │   ├── config.yml ────────────────────────► Template configuration
│   │   └── privileged.yml ────────────────────► Privileged issue template
│   │
│   ├── DISCUSSION_TEMPLATE/ ──────────────────► Discussion templates
│   │   └── questions.yml ─────────────────────► Q&A template
│   │
│   ├── dependabot.yml ────────────────────────► Dependabot configuration
│   ├── labeler.yml ───────────────────────────► Labeler configuration
│   └── FUNDING.yml ───────────────────────────► Funding/sponsors info
│
├── .copier/ ──────────────────────────────────► Copier template metadata
│   ├── .copier-answers.yml.jinja ─────────────► Template answers
│   └── update_dotenv.py ──────────────────────► Dotenv update script
│
├── hooks/ ────────────────────────────────────► Template generation hooks
│   └── post_gen_project.py ───────────────────► Post-generation setup
│
├── img/ ──────────────────────────────────────► Documentation images
│   ├── dashboard.png ─────────────────────────► Dashboard screenshot
│   ├── dashboard-dark.png ────────────────────► Dark mode dashboard
│   ├── dashboard-items.png ───────────────────► Items page screenshot
│   ├── dashboard-user-settings.png ───────────► Settings screenshot
│   ├── dashboard-create.png ──────────────────► Create item screenshot
│   ├── login.png ─────────────────────────────► Login page screenshot
│   ├── docs.png ──────────────────────────────► API docs screenshot
│   ├── github-social-preview.png ─────────────► GitHub preview image
│   └── github-social-preview.svg ─────────────► GitHub preview SVG
│
├── docker-compose.yml ────────────────────────► Main Docker Compose config
├── docker-compose.override.yml ───────────────► Local development overrides
├── docker-compose.traefik.yml ────────────────► Traefik reverse proxy config
│
├── .env ──────────────────────────────────────► Environment variables
├── .gitignore ────────────────────────────────► Root git ignore rules
├── .gitattributes ────────────────────────────► Git attributes configuration
├── .pre-commit-config.yaml ───────────────────► Pre-commit hooks config
│
├── copier.yml ────────────────────────────────► Copier template configuration
│
├── README.md ─────────────────────────────────► Project main documentation
├── development.md ────────────────────────────► Development guide
├── deployment.md ─────────────────────────────► Deployment guide
├── release-notes.md ──────────────────────────► Release notes/changelog
├── LICENSE ───────────────────────────────────► Project license
└── SECURITY.md ───────────────────────────────► Security policy

```

## 📁 Key Directory Descriptions

### **Backend (`backend/`)**
Complete FastAPI application with:
- **RESTful API** with authentication and authorization
- **SQLAlchemy ORM** models and database management
- **Alembic** database migrations
- **JWT** authentication and security
- **Email** templates (MJML/HTML)
- **Comprehensive test suite** with pytest
- **CRUD operations** for all models

### **Frontend (`frontend/`)**
Modern React application featuring:
- **React 18+** with TypeScript
- **TanStack Router** for routing
- **Vite** for fast development and building
- **Chakra UI** components (custom UI library)
- **Auto-generated API client** from OpenAPI spec
- **Playwright** E2E tests
- **Dark mode** support
- **Responsive design**

### **Infrastructure**
- **Docker** multi-container setup
- **Docker Compose** for local development
- **Traefik** reverse proxy (optional)
- **Nginx** for frontend serving
- **PostgreSQL** database
- **MailCatcher** for email testing (dev)

### **CI/CD**
- **GitHub Actions** workflows
- **Automated testing** (backend + E2E)
- **Automated deployment** (staging + production)
- **Code quality** checks (linting, formatting)
- **Client generation** automation

### **Developer Experience**
- **Hot reload** for both frontend and backend
- **Pre-commit hooks** for code quality
- **Automated code formatting** (Ruff for Python, Biome for TypeScript)
- **Type safety** throughout the stack
- **Comprehensive documentation**

## 🎯 Key Features

✅ **Full-stack TypeScript + Python**
✅ **Auto-generated API client** (OpenAPI)
✅ **JWT authentication** with refresh tokens
✅ **Role-based access control** (admin/user)
✅ **Email verification** and password reset
✅ **Dark mode** support
✅ **Responsive design**
✅ **Database migrations** (Alembic)
✅ **Comprehensive testing** (pytest + Playwright)
✅ **Docker** containerization
✅ **CI/CD** pipelines
✅ **Production-ready** configurations
