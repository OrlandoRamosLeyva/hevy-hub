import os
from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_STATE = os.getenv("ENV_STATE", "dev")


class BaseConfig(BaseSettings):
    ENV_STATE: str = "dev"
    model_config = SettingsConfigDict(
        env_file=f".env.{ENV_STATE}", extra="ignore", case_sensitive=False
    )


class GeneralConfig(BaseConfig):
    LOG_LEVEL: str = "DEBUG"
    APP_NAME: str = "Personal Hub"


class SupaBaseConfig(BaseConfig):
    SUPABASE_DATABASE_URL: str = ""
    SUPABASE_URL: str = ""
    SUPABASE_KEY: str = ""


class HevyConfig(BaseConfig):
    HEVY_API_KEY: str = ""
    HEVY_CLIENT_ID: str = ""
    HEVY_CLIENT_SECRET: SecretStr = SecretStr("")
    HEVY_REDIRECT_URI: str = "http://localhost:8000/oauth/callback"
    HEVY_TOKEN_ENCRYPTION_KEY: SecretStr = SecretStr("")


@lru_cache
def get_config() -> GeneralConfig:
    return GeneralConfig()


@lru_cache
def get_config_supabase() -> SupaBaseConfig:
    return SupaBaseConfig()


@lru_cache
def get_config_hevy() -> HevyConfig:
    return HevyConfig()


config = get_config()
supabase_config = get_config_supabase()
hevy_config = get_config_hevy()
