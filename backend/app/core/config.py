"""Application configuration settings"""
from pathlib import Path
from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings

# Path to .env file at project root (one level up from app directory)
ENV_FILE = Path(__file__).resolve().parent.parent.parent / ".env"


class Settings(BaseSettings):
    """Application settings"""

    # Database
    database_url: str = Field(
        default="postgresql+asyncpg://postgres:1234@127.0.0.1:5432/incard",
        description="Database connection URL",
    )

    # MinIO
    minio_endpoint: str = Field(
        default="127.0.0.1:9000", description="MinIO endpoint"
    )
    minio_access_key: str = Field(default="minioadmin", description="MinIO access key")
    minio_secret_key: str = Field(default="minioadmin", description="MinIO secret key")
    minio_secure: bool = Field(default=False, description="Use HTTPS for MinIO")
    minio_bucket: str = Field(default="incard", description="MinIO bucket name")

    # Security
    secret_key: str = Field(
        default="dev-secret-key-change-in-production",
        description="JWT secret key",
    )
    algorithm: str = Field(default="HS256", description="JWT algorithm")
    access_token_expire_minutes: int = Field(
        default=60, description="Access token expiration in minutes"
    )

    # CORS
    cors_origins: list[str] = Field(
        default=["http://127.0.0.1:3399", "http://127.0.0.1:3399"], description="CORS allowed origins"
    )

    # API
    api_v1_prefix: str = Field(default="/api/v1", description="API v1 prefix")

    class Config:
        env_file = str(ENV_FILE) if ENV_FILE.exists() else None
        env_file_encoding = "utf-8"
        case_sensitive = False


settings = Settings()
