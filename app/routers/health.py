from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.core.database import db
from app.utils.logs import setup_logger

logger = setup_logger()
router = APIRouter(tags=["health"])


@router.get("/health", status_code=status.HTTP_200_OK)
async def check_health():
    if db.pool is None:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "error", "db": "disconnected"},
        )

    try:
        async with db.pool.acquire() as conn:
            await conn.fetchval("SELECT 1")
        return {"status": "ok", "db": "connected"}
    except Exception:
        logger.exception("❌ Health check failed: DB not responding")
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "error", "db": "disconnected"},
        )
