# backend/services/summary_service.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Service layer for summary endpoints.
#   Provides KPI (key performance indicator) summaries.
#
# NOTES:
#   - Currently returns static/mock KPI values.
#   - Replace with DB/test-results aggregation when integrating.
#   - Shape aligns with backend/schemas/summary.py.
# ──────────────────────────────────────────────────────────────────────────────

from backend.schemas.summary import KpiSummaryDTO


def get_kpis(app_id: str | None, date_from: str | None, date_to: str | None):
    """
    Return KPI summary for an optional app and date range.

    Args:
      app_id: optional → filter KPIs for a specific app.
      date_from/date_to: optional ISO date strings to constrain range.

    Returns:
      KpiSummaryDTO object with counts, rates, and metadata.

    [MOCK DATA - BEGIN]
      Hard-coded KPI values for development/testing.
      Replace with DB/test-results aggregation query.
    [MOCK DATA - END]
    """
    # TODO: replace with DB queries later
    return KpiSummaryDTO(
        total_tests=12453,
        executed=3200,
        passed=2816,
        failed=256,
        blocked=128,
        skipped=0,
        flaky=47,
        pass_rate=0.88,
        avg_duration_sec=92.4,
        last_run_at="2025-09-16T02:14:07Z",
    )