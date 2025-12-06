# backend/routers/jenkins.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Router for Jenkins-related endpoints.
#   Provides job status information via the service layer.
#
# NOTES:
#   - Relies on backend/services/jenkins_service.py for actual Jenkins API calls.
#   - Exceptions are caught and surfaced as HTTP 502 errors.
# ──────────────────────────────────────────────────────────────────────────────

from fastapi import APIRouter, HTTPException
from backend.services.jenkins_service import list_jobs_status

router = APIRouter()


@router.get("/jobs")
async def jobs():
    """
    GET /jobs
    Returns the status of Jenkins jobs.

    Flow:
      1. Call list_jobs_status() service (handles Jenkins API or mock).
      2. Return results to the client.

    [REAL API - TODO]:
      Ensure list_jobs_status() integrates with the live Jenkins API.
      If ENABLE_MOCKS is True in settings, service may still provide mock data.
    """
    try:
        return await list_jobs_status()
    except Exception as e:
        # On error, respond with 502 Bad Gateway so client sees integration failure
        raise HTTPException(status_code=502, detail=str(e))