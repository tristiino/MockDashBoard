# backend/routers/metrics.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Router for metrics-related endpoints (pass rate trends, failure breakdowns).
#   Provides data for charts and reports consumed by the frontend.
#
# NOTES:
#   - Relies on backend/services/metrics_service.py for the actual data source.
#   - Service functions may currently return mock data; replace with DB/API calls.
# ──────────────────────────────────────────────────────────────────────────────

from fastapi import APIRouter, Query
from backend.schemas.metrics import TimeSeriesDTO, CategoricalSeriesDTO, Interval
from backend.services.metrics_service import pass_rate_trend, failures_by_suite

# Router with prefix and tag for OpenAPI grouping
router = APIRouter(prefix="/api/v1/metrics", tags=["metrics"])


@router.get("/pass-rate/trend", response_model=TimeSeriesDTO)
def pass_rate(
    app_id: str | None = None,
    interval: Interval = "day",
    date_from: str | None = Query(None),
    date_to: str | None = Query(None),
):
    """
    GET /api/v1/metrics/pass-rate/trend
    Returns time-series data for pass rate trends.

    Args:
      app_id: optional → filter by app.
      interval: str → "day", "week", etc.
      date_from/date_to: optional → restrict date range.

    [REAL API - TODO]:
      Ensure pass_rate_trend() integrates with DB/test results service
      instead of returning mock/static data.
    """
    return pass_rate_trend(app_id, interval, date_from, date_to)


@router.get("/failures/by-suite", response_model=CategoricalSeriesDTO)
def failures(app_id: str | None = None, limit: int = 10):
    """
    GET /api/v1/metrics/failures/by-suite
    Returns a categorical series showing which test suites
    have the highest number of failures.

    Args:
      app_id: optional → filter by app.
      limit: int → max number of suites to return (default=10).

    [REAL API - TODO]:
      Ensure failures_by_suite() integrates with DB/test results service
      instead of returning mock/static data.
    """
    return failures_by_suite(app_id, limit)