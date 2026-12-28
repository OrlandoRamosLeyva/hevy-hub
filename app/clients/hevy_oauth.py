from urllib.parse import urlencode

import httpx

from app.core.config import HevyConfig
from app.schemas.hevy_oauth import HevyTokenResponse

AUTHORIZE_URL = "https://hevy.com/oauth/authorize"
TOKEN_URL = "https://hevy.com/api/token"


class HevyOAuthError(Exception):
    """Sanitized failure; never contains provider response or credentials."""


class HevyOAuthClient:
    """OAuth client, separate from the existing personal API-key client."""

    def __init__(self, settings: HevyConfig):
        self.settings = settings

    def authorization_url(self, state: str) -> str:
        """Build the Hevy consent URL using the app's configured permissions."""
        query = urlencode(
            {
                "client_id": self.settings.HEVY_CLIENT_ID,
                "redirect_uri": self.settings.HEVY_REDIRECT_URI,
                "state": state,
            }
        )
        return f"{AUTHORIZE_URL}?{query}"

    async def exchange_code(self, code: str) -> HevyTokenResponse:
        """Exchange a single-use code on the server, without logging secrets."""
        try:
            async with httpx.AsyncClient(
                timeout=10.0, follow_redirects=False
            ) as client:
                response = await client.post(
                    TOKEN_URL,
                    data={
                        "grant_type": "authorization_code",
                        "code": code,
                        "client_id": self.settings.HEVY_CLIENT_ID,
                        "client_secret": (
                            self.settings.HEVY_CLIENT_SECRET.get_secret_value()
                        ),
                    },
                    headers={"Accept": "application/json"},
                )
                response.raise_for_status()
                tokens = HevyTokenResponse.model_validate(response.json())
                if not (
                    tokens.access_token.get_secret_value()
                    and tokens.refresh_token.get_secret_value()
                ):
                    raise HevyOAuthError("Invalid token response")
                return tokens
        except (httpx.HTTPError, ValueError):
            raise HevyOAuthError("Hevy token exchange failed") from None
