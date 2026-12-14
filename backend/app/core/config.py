from functools import lru_cache
from pydantic import field_validator, model_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "ShopSphere Enterprise E-Commerce API"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = False

    # PostgreSQL (Supabase / Render / Docker); SQLite fallback for local dev
    DATABASE_URL: str = "sqlite:///./shopsphere.db"

    SECRET_KEY: str = "dev-only-secret-key-change-in-production-shopsphere-2026"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 120

    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]

    @field_validator("DATABASE_URL", mode="before")
    @classmethod
    def normalize_database_url(cls, v: str) -> str:
        if isinstance(v, str) and v.startswith("postgres://"):
            return v.replace("postgres://", "postgresql://", 1)
        return v

    @model_validator(mode="after")
    def validate_production_db(self):
        if self.ENVIRONMENT.lower() == "production" and (
            not self.DATABASE_URL or self.DATABASE_URL.startswith("sqlite")
        ):
            raise ValueError(
                "DATABASE_URL must be set to a PostgreSQL URI in production (SQLite fallback is disabled)."
            )
        return self

    class Config:
        env_file = ".env"
        extra = "ignore"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
