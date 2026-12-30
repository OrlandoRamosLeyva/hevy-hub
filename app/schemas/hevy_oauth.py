from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field, SecretStr


class HevyTokenResponse(BaseModel):
    """Credentials from Hevy's authorization-code exchange, server-side only."""

    access_token: SecretStr
    refresh_token: SecretStr
    token_type: Literal["Bearer"]
    expires_in: int = Field(gt=0)
    user_id: UUID
