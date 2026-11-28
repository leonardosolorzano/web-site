"""Application configuration loaded from environment variables."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings for the Vibi backend.

    Values can be overridden via environment variables or a ``.env`` file.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=True,
    )

    APP_NAME: str = "Vibi"

    # Database. Async URL for the app; Alembic strips the +aiosqlite part.
    DATABASE_URL: str = "sqlite+aiosqlite:///./vibi.db"

    # Auth / JWT
    SECRET_KEY: str = "dev-secret-change-me-please-make-it-long-and-random"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    # Set to True when serving over HTTPS in production.
    SECURE_COOKIES: bool = False

    # CORS
    CORS_ORIGINS: list[str] = ["http://localhost:3000"]

    # File uploads
    UPLOAD_DIR: str = "uploads"
    MAX_UPLOAD_SIZE_BYTES: int = 5 * 1024 * 1024  # 5 MB
    ALLOWED_IMAGE_TYPES: list[str] = ["image/jpeg", "image/png", "image/webp"]

    # API
    API_V1_PREFIX: str = "/api/v1"


settings = Settings()
