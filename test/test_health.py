from unittest.mock import AsyncMock, patch


async def test_root_endpoint(async_client):
    """Test that the root endpoint responds."""
    response = await async_client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


async def test_health_check_db_connected(async_client):
    """Test /health simulating a healthy DB response."""
    # Mock the database pool to avoid hitting Supabase
    with patch("app.routers.health.db.pool") as mock_pool:
        # Simulamos la conexión y la query "SELECT 1"
        mock_conn = AsyncMock()
        mock_conn.fetchval.return_value = 1
        mock_pool.acquire.return_value.__aenter__.return_value = mock_conn

        response = await async_client.get("/health")

        assert response.status_code == 200
        assert response.json() == {"status": "ok", "db": "connected"}


async def test_health_check_db_disconnected(async_client):
    """Test /health simulating the pool is None (DB down)."""
    with patch("app.routers.health.db.pool", None):
        response = await async_client.get("/health")

        assert response.status_code == 503
        assert response.json() == {"status": "error", "db": "disconnected"}
