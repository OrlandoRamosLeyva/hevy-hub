import logging
from unittest.mock import AsyncMock
from urllib.parse import parse_qs, urlsplit

import httpx
import pytest

from app.core.config import HevyConfig
from app.routers import hevy_oauth
from app.services import hevy_oauth as state_service
from app.utils.logs import OAuthAccessLogFilter


@pytest.fixture
def oauth_settings(monkeypatch):
    cfg = HevyConfig(
        ENV_STATE="dev",
        HEVY_CLIENT_ID="test-client",
        HEVY_CLIENT_SECRET="fake-test-secret",
        HEVY_REDIRECT_URI="http://localhost:8000/oauth/callback",
    )
    monkeypatch.setattr(hevy_oauth, "hevy_config", cfg)
    return cfg


async def start_login(client):
    response = await client.get("/auth/hevy/login")
    assert response.status_code == 302
    url = urlsplit(response.headers["location"])
    assert (url.scheme, url.netloc, url.path) == (
        "https",
        "hevy.com",
        "/oauth/authorize",
    )
    params = parse_qs(url.query)
    assert params["client_id"] == ["test-client"]
    assert params["redirect_uri"] == ["http://localhost:8000/oauth/callback"]
    assert "test-secret" not in response.headers["location"]
    assert "HttpOnly" in response.headers["set-cookie"]
    assert "SameSite=lax" in response.headers["set-cookie"]
    assert response.headers["cache-control"] == "no-store"
    return params["state"][0]


async def test_login_and_exchange(async_client, oauth_settings, monkeypatch):
    state = await start_login(async_client)
    real_client = httpx.AsyncClient
    requests = []

    def token_endpoint(request):
        requests.append(request)
        assert str(request.url) == "https://hevy.com/api/token"
        assert request.method == "POST"
        assert parse_qs(request.content.decode()) == {
            "grant_type": ["authorization_code"],
            "code": ["fake-code"],
            "client_id": ["test-client"],
            "client_secret": ["fake-test-secret"],
        }
        return httpx.Response(
            200,
            json={
                "access_token": "fake-access",
                "refresh_token": "fake-refresh",
                "expires_in": 3600,
                "token_type": "Bearer",
                "user_id": "5c3a9b8e-1f2d-4e6a-9b7c-0d1e2f3a4b5c",
            },
        )

    monkeypatch.setattr(
        httpx,
        "AsyncClient",
        lambda **kwargs: real_client(
            transport=httpx.MockTransport(token_endpoint), **kwargs
        ),
    )
    response = await async_client.get(
        "/oauth/callback", params={"state": state, "code": "fake-code"}
    )
    assert response.status_code == 200
    assert len(requests) == 1
    assert "fake-access" not in response.text
    assert "fake-refresh" not in response.text
    assert "fake-code" not in response.text
    assert response.headers["cache-control"] == "no-store"
    assert response.headers["referrer-policy"] == "no-referrer"
    assert "Max-Age=0" in response.headers["set-cookie"]

    # Browser cookie is cleared, so replay cannot initiate another exchange.
    replay = await async_client.get(
        "/oauth/callback", params={"state": state, "code": "fake-code"}
    )
    assert replay.status_code == 400
    assert len(requests) == 1


@pytest.mark.parametrize("scenario", ["mismatch", "expired", "denied", "missing_code"])
async def test_callback_rejected(async_client, oauth_settings, monkeypatch, scenario):
    state = await start_login(async_client)
    exchange = AsyncMock()
    monkeypatch.setattr(hevy_oauth.HevyOAuthClient, "exchange_code", exchange)
    params = {"state": state, "code": "fake-code"}
    if scenario == "mismatch":
        params["state"] = "wrong-token"
    elif scenario == "expired":
        now = state_service.time.time()
        monkeypatch.setattr(state_service.time, "time", lambda: now + 601)
    elif scenario == "denied":
        params = {"state": state, "error": "access_denied"}
    else:
        params.pop("code")
    response = await async_client.get("/oauth/callback", params=params)
    assert response.status_code == 400
    exchange.assert_not_awaited()


@pytest.mark.parametrize("status,payload", [(401, {"error": "fake-secret"}), (200, {})])
async def test_bad_token_response(
    async_client, oauth_settings, monkeypatch, status, payload
):
    state = await start_login(async_client)
    real_client = httpx.AsyncClient
    monkeypatch.setattr(
        httpx,
        "AsyncClient",
        lambda **kwargs: real_client(
            transport=httpx.MockTransport(
                lambda req: httpx.Response(status, json=payload)
            ),
            **kwargs,
        ),
    )
    response = await async_client.get(
        "/oauth/callback", params={"state": state, "code": "fake-code"}
    )
    assert response.status_code == 502
    assert "fake-secret" not in response.text


async def test_login_unconfigured(async_client, monkeypatch):
    monkeypatch.setattr(
        hevy_oauth,
        "hevy_config",
        HevyConfig(HEVY_CLIENT_ID="", HEVY_CLIENT_SECRET=""),
    )
    assert (await async_client.get("/auth/hevy/login")).status_code == 503


async def test_https_cookie(async_client, oauth_settings):
    oauth_settings.HEVY_REDIRECT_URI = "https://example.com/oauth/callback"
    response = await async_client.get("/auth/hevy/login")
    cookie = response.headers["set-cookie"]
    assert cookie.startswith("__Host-hevy_oauth_state=")
    assert "Secure" in cookie


def test_tampered_state():
    state, cookie = state_service.create_state("fake-key")
    assert state_service.verify_state(state, cookie, "fake-key")
    assert not state_service.verify_state(state, cookie + "x", "fake-key")
    assert not state_service.verify_state(state, cookie, "different-key")


def test_access_log_filter():
    for path in ("/oauth/callback", "/auth/hevy/callback"):
        r = logging.LogRecord(
            "uvicorn.access",
            logging.INFO,
            "",
            0,
            "GET %s",
            (path + "?code=fake-code",),
            None,
        )
        assert not OAuthAccessLogFilter().filter(r)
    r = logging.LogRecord(
        "uvicorn.access", logging.INFO, "", 0, "GET /health", (), None
    )
    assert OAuthAccessLogFilter().filter(r)
