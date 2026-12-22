# Hevy Hub

Hevy Hub is a personal backend project designed to centralize fitness data and integrate with the [Hevy API](https://api.hevyapp.com/docs/).

Built with FastAPI and PostgreSQL, the project focuses on REST API development, third-party integrations, asynchronous database operations, and maintainable backend architecture.

**Status:** Work in progress. The body measurements module is implemented, and workout synchronization is planned.

## Features

- REST endpoints for creating, updating, and retrieving body measurements.
- Paginated queries and date-based filtering.
- Input validation and response schemas with Pydantic.
- Asynchronous PostgreSQL connections with connection pooling.
- Versioned SQL migrations for measurements, exercises, routines, and workouts.
- Docker-based development environment.
- Structured logging, error handling, and basic automated tests.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python & FastAPI | REST API development |
| PostgreSQL / Supabase | Database |
| asyncpg | Asynchronous database access |
| Pydantic | Data validation and configuration |
| Docker & Docker Compose | Development environment |
| Pytest & HTTPX | API testing |
| Ruff | Code linting and formatting |

## Project Structure

```text
hevy-hub/
├── app/
│   ├── core/           # Configuration and database connection
│   ├── dependencies/   # Shared dependencies
│   ├── routers/        # API endpoints
│   ├── schemas/        # Request and response models
│   ├── services/       # Business logic and SQL queries
│   ├── utils/          # Logging utilities
│   └── main.py         # Application entry point
├── supabase/
│   └── migrations/     # Versioned database schema
├── test/               # Automated tests
├── docs/               # Development conventions
├── .env.example
├── Dockerfile
└── docker-compose.yaml
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Application status |
| GET | `/health` | Database health check |
| POST | `/measurements/` | Create or update a measurement |
| GET | `/measurements/` | List measurements with pagination |
| GET | `/measurements/{target_date}` | Retrieve a measurement by date |

## Getting Started

### Prerequisites

- Git
- Docker and Docker Compose
- A PostgreSQL database (Supabase is used in this project)

### 1. Clone the repository

```bash
git clone https://github.com/OrlandoRamosLeyva/hevy-hub.git
cd hevy-hub
```

### 2. Configure environment variables

```bash
cp .env.example .env.dev
```

Update `.env.dev` with your database connection string and preferred configuration:

```env
SUPABASE_DATABASE_URL=postgresql://user:password@host:6543/postgres
APP_NAME=Hevy Hub
LOG_LEVEL=INFO
```

Use your own database credentials. Never commit real secrets.

When using the Supabase transaction pooler (port 6543), prepared statement caching is disabled in the asyncpg configuration to ensure compatibility.

### 3. Set up the database

Apply the SQL migrations in `supabase/migrations/` in chronological order to your PostgreSQL database.

### 4. Start the application

```bash
docker compose up --build
```

- Interactive API documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## Example Request

Create a body measurement using sample data:

```bash
curl -X POST http://localhost:8000/measurements/ \
  -H "Content-Type: application/json" \
  -d '{"date":"2026-01-01","weight_kg":70.0}'
```

If a measurement already exists for the same date, the endpoint updates the provided fields.

## Testing

Run the existing tests inside the development container:

```bash
docker compose exec apicontainer pytest -v
```

The current test suite covers the root endpoint and database health-check scenarios using mocked database connections.

## Roadmap

- [x] FastAPI application structure and Docker environment
- [x] Asynchronous PostgreSQL connection pool
- [x] Database schema and migrations
- [x] Body measurements API
- [x] Basic health-check tests
- [ ] Hevy API integration
- [ ] Workout and routine synchronization
- [ ] Incremental synchronization of updated records
- [ ] Additional unit and integration tests
- [ ] Authentication before public deployment

## Project Goals

The purpose of this project is to develop practical experience with backend engineering and API integrations by solving a real personal use case, while applying software development practices that can be reused in future projects.
