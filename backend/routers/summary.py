# backend/routers/summary.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Router for summary endpoints.
#   Provides high-level KPI (key performance indicator) summaries.
#
# NOTES:
#   - Relies on backend/services/summary_service.py for the actual data source.
#   - Service functions may currently return mock data; replace with DB/API calls.
# ──────────────────────────────────────────────────────────────────────────────

from fastapi import APIRouter, Query
from backend.schemas.summary import KpiSummaryDTO
from backend.services.summary_service import get_kpis

# Router with prefix and tag for OpenAPI grouping
router = APIRouter(prefix="/api/v1/summary", tags=["summary"])


@router.get("/kpis", response_model=KpiSummaryDTO)
def kpis(
    app_id: str | None = None,
    date_from: str | None = Query(None, description="ISO date"),
    date_to: str | None = Query(None, description="ISO date"),
):
    """
    GET /api/v1/summary/kpis
    Returns KPI summary for an optional app and date range.

    Args:
      app_id: optional → filter KPIs for a specific app.
      date_from/date_to: optional ISO date strings to constrain range.

    [REAL API - TODO]:
      Ensure get_kpis() integrates with DB or analytics service
      instead of returning mock/static data.
    """
    return get_kpis(app_id, date_from, date_to)