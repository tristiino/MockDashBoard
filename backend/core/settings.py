# ──────────────────────────────────────────────────────────────────────────────
# SETTINGS: Centralized configuration for Test Dashboard
# PURPOSE: Loads environment variables via Pydantic. Provides defaults for
#          development and flags to toggle legacy routes or mocks.
# NOTE:
#   - Values are read from `.env` at project root (see Config class).
#   - Mock defaults are safe for local dev; replace with real values in prod.
# ──────────────────────────────────────────────────────────────────────────────

from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl, field_validator
from typing import List


class Settings(BaseSettings):
    # Feature toggles
    ENABLE_LEGACY_ROUTES: bool = True
    ENABLE_MOCKS: bool = True   # [MOCK DATA FLAG] set False when real APIs live

    # App
    APP_ENV: str = "dev"        # dev | staging | prod
    APP_DEBUG: bool = True

    # CORS
    CORS_ALLOW_ORIGINS: List[str] = []

    # Database
    # [MOCK DEFAULTS] - replace with real DB creds in .env for staging/prod
    DB_ENGINE: str = "postgresql"
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "test_dashboard"
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "postgres"
    DB_SSLMODE: str = "prefer"

    # Jenkins API
    # [REAL API - TODO] populate these in .env for pipeline integration
    JENKINS_BASE_URL: str = ""
    JENKINS_USER: str = ""
    JENKINS_API_TOKEN: str = ""
    JENKINS_CRUMB_HEADER: str = ""   # e.g., Jenkins-Crumb
    JENKINS_CRUMB_VALUE: str = ""
    JENKINS_JOBS: str = "Yellowstone,Tromso,BlueSif,GotA,TVM"

    # Jama API
    # [REAL API - TODO] populate in .env once credentials are available
    JAMA_BASE_URL: str = ""
    JAMA_AUTH_TYPE: str = "pat"      # pat | basic | oauth2
    JAMA_PAT: str = ""
    JAMA_USER: str = ""
    JAMA_PASSWORD: str = ""
    JAMA_CLIENT_ID: str = ""
    JAMA_CLIENT_SECRET: str = ""
    JAMA_TOKEN_URL: str = ""
    JAMA_PROJECT_KEYS: str = "ENG,QA"

    # ───────────────────────────────
    # Validators
    # ───────────────────────────────
    @field_validator("CORS_ALLOW_ORIGINS", mode="before")
    @classmethod
    def _cors_csv_to_list(cls, v):
        """
        Normalize CORS origins:
        - Accept CSV string or list.
        - Trim spaces, remove trailing slashes.
        """
        if isinstance(v, str):
            items = [s.strip() for s in v.split(",") if s.strip()]
        elif isinstance(v, list):
            items = v
        else:
            return []
        return [s.rstrip("/") for s in items]

    # ───────────────────────────────
    # Config
    # ───────────────────────────────
    class Config:
        env_file = ".env"       # auto-load from .env at project root
        case_sensitive = True   # enforce case sensitivity for env vars


# Global settings instance (import and use across the app)
settings = Settings()