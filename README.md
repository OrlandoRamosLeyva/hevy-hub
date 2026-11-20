# Personal Hub API - Template

A production-ready FastAPI template with PostgreSQL (Supabase), async SQL, Docker, and automated testing.

## 🚀 Tech Stack

- **Framework:** FastAPI
- **Database:** PostgreSQL (via Supabase)
- **DB Driver:** `asyncpg` (with connection pooling)
- **Containerization:** Docker & Docker Compose
- **Testing:** Pytest + httpx (async)
- **Linting/Formatting:** Ruff
- **Logging:** `colorlog` (formatted console logs)

## 📂 Project Structure

```text
personal-hub/
├── app/
│   ├── core/           # Config, database connection
│   ├── routers/        # API endpoints (controllers)
│   ├── services/       # Business logic & DB queries
│   ├── schemas/        # Pydantic models
│   ├── utils/          # Helpers (logger, etc.)
│   └── main.py         # App entrypoint, CORS, error handlers
├── tests/              # Unit and integration tests
├── .env.example        # Environment variables template
├── docker-compose.yml  # Dev environment
├── Dockerfile          # Multi-stage build (dev/prod)
├── pytest.ini          # Pytest configuration
├── requirements.txt    # Production dependencies
└── requirements-dev.txt # Development dependencies (pytest, ruff)
```

## 🛠️ Prerequisites

- [Docker](https://docs.docker.com/get-docker/) and [Docker Compose](https://docs.docker.com/compose/install/)
- [Git](https://git-scm.com/)

## 🏁 Getting Started (Development)

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd personal-hub
   ```

2. **Set up environment variables:**
   Copy the example file and add your credentials.
   ```bash
   cp .env.example .env.dev
   ```
   > ⚠️ **Important:** Edit `.env.dev` and add your Supabase database URL. Ensure the URL uses the transaction pooler (`port 6543`) and that `database.py` includes `statement_cache_size=0`.

3. **Build and run the container:**
   ```bash
   docker compose up --build
   ```

4. **Access the API:**
   - API Docs (Swagger): [http://localhost:8000/docs](http://localhost:8000/docs)
   - Health Check: [http://localhost:8000/health](http://localhost:8000/health)

## 🔧 Environment Variables

The project uses `.env` files per environment. These files are **NOT** tracked by Git.

| File | Environment | Usage |
|------|-------------|-------|
| `.env.example` | Template | Reference for required variables |
| `.env.dev` | Development | Local Supabase credentials |
| `.env.prd` | Production | Real production credentials |

**Variables:**
- `SUPABASE_DATABASE_URL`: PostgreSQL connection string.
- `SECRET_KEY`: Secret key for JWT/Auth (generate a random string).
- `LOG_LEVEL`: Logging level (DEBUG, INFO, WARNING, ERROR).
- `ENV_CONFIG`: Environment mode (`Development` or `Production`).

## 🧪 Running Tests

Tests use `httpx` with `ASGITransport` to run the API in-memory (no need for a running server).

```bash
# If you are inside the Dev Container terminal:
pytest -v

# If you are in your local Windows terminal:
docker compose exec apicontainer pytest -v
```

## 🐳 Docker Stages

- **`dev`**: Hot-reload enabled, mounts local code, includes dev dependencies (pytest, ruff).
- **`prod`**: Optimized for size and security, runs as a non-root user, uses `gunicorn` with multiple workers.

To run in production mode:
```bash
docker compose -f docker-compose.prod.yml up --build -d
```

## ⚠️ Known Issues & Notes

- **Supabase Pooler (Port 6543):** Because it uses PgBouncer, prepared statements must be disabled in `asyncpg` to avoid `DuplicatePreparedStatementError`. This is already handled in `core/database.py` with `statement_cache_size=0`.
- **IPv6 on Windows:** If Docker cannot reach Supabase, ensure IPv6 is enabled in Docker Desktop (Settings > Resources > Network).
- **OneDrive:** Do not place this project in a OneDrive-synced folder. File locking will cause Docker/Python to crash randomly. Use a standard path like `C:\Dev\personal-hub`.
```