from urllib.parse import urlsplit

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse, RedirectResponse, Response

from app.clients.hevy_oauth import HevyOAuthClient, HevyOAuthError
from app.core.config import hevy_config
from app.services.hevy_oauth import STATE_TTL, create_state, verify_state
from app.utils.logs import setup_logger

logger = setup_logger()

router = APIRouter(tags=["Hevy OAuth"])
NO_STORE = {"Cache-Control": "no-store", "Referrer-Policy": "no-referrer"}


def _configured() -> bool:
    """Allow HTTP only for local development, and require a matching callback."""
    uri = urlsplit(hevy_config.HEVY_REDIRECT_URI)
    return bool(
        hevy_config.HEVY_CLIENT_ID
        and hevy_config.HEVY_CLIENT_SECRET.get_secret_value()
        and uri.hostname
        and not uri.username
        and not uri.password
        and not uri.query
        and not uri.fragment
        and uri.path in ("/oauth/callback", "/auth/hevy/callback")
        and (
            uri.scheme == "https"
            or (
                uri.scheme == "http"
                and uri.hostname in ("localhost", "127.0.0.1", "::1")
                and hevy_config.ENV_STATE == "dev"
            )
        )
    )


def _cookie_settings() -> tuple[str, bool]:
    secure = urlsplit(hevy_config.HEVY_REDIRECT_URI).scheme == "https"
    return ("__Host-hevy_oauth_state" if secure else "hevy_oauth_state"), secure


def _result(status: int, detail: str, *, clear: bool = True) -> Response:
    response = JSONResponse({"detail": detail}, status_code=status, headers=NO_STORE)
    if clear:
        name, secure = _cookie_settings()
        response.delete_cookie(
            name, path="/", secure=secure, httponly=True, samesite="lax"
        )
    return response


@router.get("/auth/hevy/login")
async def login():
    """Start OAuth, binding a random state to the initiating browser."""
    if not _configured():
        return _result(503, "Hevy OAuth is not configured", clear=False)

    state, cookie = create_state(hevy_config.HEVY_CLIENT_SECRET.get_secret_value())
    name, secure = _cookie_settings()
    response = RedirectResponse(
        HevyOAuthClient(hevy_config).authorization_url(state),
        status_code=302,
        headers=NO_STORE,
    )
    response.set_cookie(
        name,
        cookie,
        max_age=STATE_TTL,
        path="/",
        secure=secure,
        httponly=True,
        samesite="lax",
    )
    return response


@router.get("/oauth/callback")
@router.get("/auth/hevy/callback", include_in_schema=False)
async def callback(request: Request):
    """Validate the OAuth callback and verify the token exchange."""
    if not _configured():
        return _result(503, "Hevy OAuth is not configured", clear=False)

    # Read query parameters manually so validation errors cannot echo a code.
    query = request.query_params
    state = query.get("state")
    name, _ = _cookie_settings()
    cookie = request.cookies.get(name)
    if (
        len(query.getlist("state")) != 1
        or not state
        or not cookie
        or not verify_state(
            state, cookie, hevy_config.HEVY_CLIENT_SECRET.get_secret_value()
        )
    ):
        return _result(400, "Invalid or expired OAuth state")

    if query.get("error"):
        return _result(400, "Hevy authorization was declined or failed")

    code = query.get("code")
    if len(query.getlist("code")) != 1 or not code:
        return _result(400, "Missing authorization code")

    try:
        token = await HevyOAuthClient(hevy_config).exchange_code(code)
        logger.info(f"User {token.user_id} give authorization")

    except HevyOAuthError:
        return _result(502, "Could not exchange the Hevy authorization code")

    # Phase 1 intentionally discards tokens after validating the exchange.
    # Persistent encrypted storage and refresh are a separate phase.
    return _result(200, "Hevy OAuth exchange successful; tokens not retained")
