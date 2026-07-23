from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    BINANCE_API_KEY: str = ""
    BINANCE_SECRET: str = ""

    TELEGRAM_TOKEN: str = ""
    CHAT_ID: str = ""

    LOG_LEVEL: str = "INFO"
    TIMEOUT: int = 30


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
