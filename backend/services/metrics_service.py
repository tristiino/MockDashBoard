# backend/services/metrics_service.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Service layer for metrics endpoints (pass rate trends, failures by suite).
#   Currently returns static/mock values for frontend visualization.
#
# NOTES:
#   - Replace mock DTOs with DB/test-results queries when integrating.
#   - Shapes align with backend/schemas/metrics.py.
# ──────────────────────────────────────────────────────────────────────────────

from backend.schemas.metrics import (
    TimeSeriesDTO,
    PassRatePoint,
    CategoricalSeriesDTO,
    CategoricalItem,
)


def pass_rate_trend(
    app_id: str | None,
    interval: str,
    date_from: str | None,
    date_to: str | None,
):
    """
    Build a time-series of pass rates.

    Args:
      app_id: optional → filter by app.
      interval: "day" | "week" | "month".
      date_from/date_to: optional ISO date strings to filter range.

    Returns:
      TimeSeriesDTO with points for the given interval.

    [MOCK DATA - BEGIN]
      Static values for development/testing.
      Replace with DB/test-results query grouped by interval.
    [MOCK DATA - END]
    """
    return TimeSeriesDTO(
        series=[
            PassRatePoint(ts="2025-09-01T00:00:00Z", pass_rate=0.86, executed=190),
            PassRatePoint(ts="2025-09-02T00:00:00Z", pass_rate=0.90, executed=210),
        ],
        interval=interval if interval in ("day", "week", "month") else "day",
    )


def failures_by_suite(app_id: str | None, limit: int = 10):
    """
    Build a categorical breakdown of failures by suite.

    Args:
      app_id: optional → filter by app.
      limit: int → max number of suites to return.

    Returns:
      CategoricalSeriesDTO with suite-level failure counts.

    [MOCK DATA - BEGIN]
      Static values for development/testing.
      Replace with DB/test-results query grouped by suite.
    [MOCK DATA - END]
    """
    return CategoricalSeriesDTO(
        dimension="suite",
        items=[
            CategoricalItem(label="Checkout", failed=42, executed=310),
            CategoricalItem(label="Auth", failed=31, executed=255),
        ][:limit],
    )