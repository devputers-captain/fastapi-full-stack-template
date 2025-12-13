# FastAPI Frontend

Modern React + TypeScript frontend for the Full-Stack FastAPI Template.

## Features

- **React 18** with TypeScript
- **TanStack Router** for type-safe routing
- **TanStack Query** for data fetching
- **Chakra UI** for beautiful, accessible components
- **Vite** for lightning-fast development
- **Biome** for linting and formatting
- **Playwright** for E2E testing

## Setup

### Requirements

- Node.js 20+
- npm or pnpm

### Installation

```bash
# Install dependencies
npm install

# Set up environment variables
cp src/env.example .env
# Edit .env with your API URL
```

### Running

```bash
# Development mode with hot reload
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

### Code Quality

```bash
# Lint code
npm run lint

# Format code
npm run format
```

### Testing

```bash
# Run E2E tests
npm run test

# Run tests in UI mode
npm run test:ui
```

## Project Structure

```
frontend/
├── src/
│   ├── components/        # React components
│   │   ├── Common/        # Shared components
│   │   ├── Admin/         # Admin components
│   │   ├── Items/         # Item components
│   │   ├── UserSettings/  # User settings
│   │   └── ui/            # UI components
│   ├── hooks/             # Custom React hooks
│   ├── routes/            # TanStack Router routes
│   ├── client/            # Auto-generated API client
│   ├── main.tsx           # Application entry
│   └── utils.ts           # Utility functions
├── tests/                 # E2E tests
├── public/                # Static assets
├── index.html             # HTML template
├── vite.config.ts         # Vite configuration
├── tsconfig.json          # TypeScript config
└── package.json           # Dependencies
```

## Key Technologies

### TanStack Router
File-based routing with type safety. Routes are defined in `src/routes/`.

### TanStack Query
Powerful data fetching and caching. Used for all API calls.

### Chakra UI
Component library for building accessible React apps.

### Auto-generated API Client
The API client is automatically generated from the backend's OpenAPI schema:

```bash
npm run generate-client
```

## Environment Variables

Create a `.env` file:

```bash
VITE_API_URL=http://localhost:8000/api/v1
```

## Development Tips

1. **Hot Reload**: Changes are reflected instantly during development
2. **Type Safety**: Full TypeScript coverage for type-safe development
3. **API Integration**: Auto-generated client keeps frontend in sync with backend
4. **Testing**: Write E2E tests with Playwright for critical user flows

## Deployment

The frontend can be deployed as static files:

1. Build the app: `npm run build`
2. Deploy the `dist/` folder to any static host
3. Configure the host to redirect all routes to `index.html`

Popular hosting options:
- Vercel
- Netlify
- AWS S3 + CloudFront
- Nginx (included in Docker setup)
