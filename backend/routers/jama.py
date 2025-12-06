# backend/routers/jama.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Router for Jama-related endpoints.
#   Currently fetches requirements from Jama projects using the service layer.
#
# NOTES:
#   - Relies on backend/services/jama_service.py for actual API interaction.
#   - Project keys are pulled from settings.JAMA_PROJECT_KEYS (.env).
#   - Exceptions are converted into HTTP 502 for the client.
# ──────────────────────────────────────────────────────────────────────────────

from fastapi import APIRouter, HTTPException
from backend.core.settings import settings
from backend.services.jama_service import list_requirements

router = APIRouter()


@router.get("/requirements")
async def requirements():
    """
    GET /requirements
    Returns requirements for the configured Jama project keys.

    Flow:
      1. Parse JAMA_PROJECT_KEYS from settings (.env), split into a list.
      2. Call list_requirements() service (handles Jama API).
      3. Return results to client.

    [REAL API - TODO]:
      Ensure list_requirements() integrates with live Jama API.
      If ENABLE_MOCKS is True in settings, service may still return mock data.
    """
    try:
        keys = [k.strip() for k in settings.JAMA_PROJECT_KEYS.split(",") if k.strip()]
        return await list_requirements(keys)
    except Exception as e:
        # On error, respond with 502 Bad Gateway so client sees integration failure
        raise HTTPException(status_code=502, detail=str(e))