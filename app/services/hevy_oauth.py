import hashlib
import hmac
import secrets
import time

STATE_TTL = 600


def create_state(secret: str) -> tuple[str, str]:
    """Return a random state and its signed, time-limited cookie value."""
    state = secrets.token_urlsafe(32)
    payload = f"{state}.{int(time.time())}"
    signature = hmac.new(secret.encode(), payload.encode(), hashlib.sha256).hexdigest()
    return state, f"{payload}.{signature}"


def verify_state(state: str, cookie: str, secret: str) -> bool:
    """Verify the callback against the browser cookie and enforce expiry."""
    try:
        nonce, timestamp, signature = cookie.split(".")
        payload = f"{nonce}.{timestamp}"
        expected = hmac.new(
            secret.encode(), payload.encode(), hashlib.sha256
        ).hexdigest()
        age = int(time.time()) - int(timestamp)
        return (
            0 <= age <= STATE_TTL
            and hmac.compare_digest(signature.encode(), expected.encode())
            and hmac.compare_digest(nonce.encode(), state.encode())
        )
    except (ValueError, TypeError):
        return False
