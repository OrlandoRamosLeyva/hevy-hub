from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import config
from app.routers.health import router as health_router
from app.routers.hevy_oauth import router as hevy_oauth_router
from app.routers.measurments import router as measurment_router
from app.utils.logs import setup_logger

from .core.database import db

logger = setup_logger()


# ─────────────────────────────────────────────────────────────
# 1) Lifespan: start and close the DB pool
# ─────────────────────────────────────────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Starting application in %s mode", config.ENV_STATE)
    try:
        await db.connect()
        logger.info("✅ Database pool connected")
    except Exception:
        logger.exception("❌ Failed to connect to DB at startup.")
    yield
    logger.info("🛑 Shutting down application...")
    try:
        await db.disconnect()
        logger.info("👋 Pool closed successfully")
    except Exception:
        logger.exception("❌ Error closing DB pool")


# ─────────────────────────────────────────────────────────────
# 2) FastAPI instance with metadata
# ─────────────────────────────────────────────────────────────
app = FastAPI(
    title=config.APP_NAME,
    description="Personal Hub API",
    version="0.1.0",
    lifespan=lifespan,
)

# ─────────────────────────────────────────────────────────────
# 3) CORS — allow a frontend to call the API from another origin
# ─────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React dev
        "http://localhost:5173",  # Vite dev
        "http://localhost:8000",  # Swagger local
        # "https://your-prod-domain.com",   ← uncomment when frontend is in prod
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─────────────────────────────────────────────────────────────
# 4) Global exception handler — clean 500 to client, traceback to log
# ─────────────────────────────────────────────────────────────
@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    # Full log (includes traceback, only visible to you)
    logger.exception(
        "💥 Error no manejado en %s %s",
        request.method,
        request.url.path,
    )
    # Clean response to client
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal Server Error"},
    )


# ─────────────────────────────────────────────────────────────
# 5) Validation exception handler (422) — useful for the frontend
# ─────────────────────────────────────────────────────────────
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning(
        "⚠️ Validación fallida en %s %s: %s",
        request.method,
        request.url.path,
        exc.errors(),
    )
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": "Validation error",
            "errors": exc.errors(),
        },
    )


# ─────────────────────────────────────────────────────────────
# 6) Routers
# ─────────────────────────────────────────────────────────────
app.include_router(health_router)
app.include_router(measurment_router)
app.include_router(hevy_oauth_router)


# ─────────────────────────────────────────────────────────────
# 7) Root endpoint (optional but useful)
# ─────────────────────────────────────────────────────────────
@app.get("/", tags=["root"])
async def root():
    return {"app": config.APP_NAME, "status": "running"}
