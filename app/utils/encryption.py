from cryptography.fernet import Fernet

from app.core.config import hevy_config


def encrypt_token(token: str) -> str:
    f = Fernet(hevy_config.HEVY_TOKEN_ENCRYPTION_KEY.get_secret_value())
    token_bytes = token.encode()
    encrypted_token = f.encrypt(token_bytes)
    return encrypted_token.decode()


def decrypt_token(token: str) -> str:
    f = Fernet(hevy_config.HEVY_TOKEN_ENCRYPTION_KEY.get_secret_value())
    token_bytes = token.encode()
    encrypted_token = f.decrypt(token_bytes)
    return encrypted_token.decode()
