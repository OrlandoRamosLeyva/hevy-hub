from typing import Optional

import asyncpg

from app.core.config import supabase_config
from app.utils.logs import setup_logger

logger = setup_logger()


class Database:
    """Simple wrapper around asyncpg connection pool."""

    def __init__(self):
        self.pool: Optional[asyncpg.Pool] = None

    async def connect(self):
        self.pool = await asyncpg.create_pool(
            dsn=supabase_config.SUPABASE_DATABASE_URL,
            min_size=1,
            max_size=10,
            command_timeout=60,
            statement_cache_size=0,
        )

    async def disconnect(self):
        if self.pool:
            await self.pool.close()

    def _get_pool(self) -> asyncpg.Pool:
        if self.pool is None:
            raise RuntimeError("Database pool is not initialized.")
        return self.pool

    async def fetch(self, query: str, *args):
        async with self._get_pool().acquire() as conn:
            return await conn.fetch(query, *args)

    async def fetchrow(self, query: str, *args):
        """Execute a SELECT and return ONE row (or None)."""
        logger.debug(f"Execitung queri: \n{query}")
        async with self._get_pool().acquire() as conn:
            row = await conn.fetchrow(query, *args)
        logger.info(f"Query executed: {row}")
        return row

    async def fetchval(self, query: str, *args):
        """Execute a SELECT and return a scalar value."""
        async with self._get_pool().acquire() as conn:
            return await conn.fetchval(query, *args)

    async def execute(self, query: str, *args):
        """Execute INSERT / UPDATE / DELETE. Return status string."""
        async with self._get_pool().acquire() as conn:
            return await conn.execute(query, *args)


# Global instance — reused across the app
db = Database()
