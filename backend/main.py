# backend/main.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Application entrypoint for FastAPI.
#   Configures CORS, mounts routers, and exposes health check.
#
# NOTES:
#   - Settings loaded from backend/core/settings.py (.env-backed).
#   - Legacy routes (compat) can be toggled via ENABLE_LEGACY_ROUTES.
#   - Run with: uvicorn backend.main:app --reload
# ──────────────────────────────────────────────────────────────────────────────

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routers import compat
from backend.core.settings import settings  # Env-backed configuration

# Routers
from backend.routers import meta
from backend.routers import metrics
from backend.routers import runs
from backend.routers import summary
from backend.routers import jenkins
from backend.routers import jama


def create_app() -> FastAPI:
    """
    Create and configure FastAPI app.

    Steps:
      1. Initialize app with metadata.
      2. Configure CORS origins from settings (fallback to localhost defaults).
      3. Optionally include legacy (compat) routes.
      4. Mount stable API routers for meta, metrics, runs, summary, jenkins, jama.
      5. Register health endpoint.
    """
    app = FastAPI(title="Test Dashboard API", version="1.0.0")

    # CORS from .env (fallback to common localhost origins)
    allow_origins = [str(o).rstrip("/") for o in (settings.CORS_ALLOW_ORIGINS or [])] or [
        "http://127.0.0.1:5000",
        "http://localhost:5000",
        "http://127.0.0.1:8000",
        "http://localhost:8000",
    ]
    print("CORS allow_origins:", allow_origins)  # Dev sanity log

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Legacy compat router (mock-backed, for FE already depending on old shapes)
    if settings.ENABLE_LEGACY_ROUTES:
        app.include_router(compat.router, prefix="/api", tags=["compat"])

    # Health check
    @app.get("/health")
    def health():
        """Simple health probe with current APP_ENV."""
        return {"status": "ok", "env": settings.APP_ENV}

    # Mount routers (stable, FE-friendly prefixes)
    app.include_router(meta.router,    prefix="/api/meta",    tags=["meta"])
    app.include_router(metrics.router, prefix="/api/metrics", tags=["metrics"])
    app.include_router(runs.router,    prefix="/api/runs",    tags=["runs"])
    app.include_router(summary.router, prefix="/api/summary", tags=["summary"])
    app.include_router(jenkins.router, prefix="/api/jenkins", tags=["jenkins"])
    app.include_router(jama.router,    prefix="/api/jama",    tags=["jama"])

    # Compat is mounted again explicitly to ensure legacy coverage
    app.include_router(compat.router,  prefix="/api",         tags=["compat"])
    return app


# Uvicorn entrypoint
app = create_app()
print("CORS allow_origins:", settings.CORS_ALLOW_ORIGINS)  # Dev sanity log