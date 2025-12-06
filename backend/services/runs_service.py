# backend/services/runs_service.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Service layer for run-related endpoints.
#   Provides paginated runs, run details, and run results.
#
# NOTES:
#   - Currently returns mock/static data for development.
#   - Replace with queries to DB/test-results service when integrating.
#   - Shapes align with backend/schemas/runs.py and backend/schemas/common.py.
# ──────────────────────────────────────────────────────────────────────────────

from backend.schemas.runs import (
    TestRunDTO,
    RunDetailDTO,
    RunResultDTO,
    Artifact,
    ByStatus,
    TopFailure,
)
from backend.schemas.common import Paginated


def list_runs(page: int, per_page: int, **filters):
    """
    Return a paginated list of test runs.

    Args:
      page: current page index.
      per_page: number of runs per page.
      filters: optional filters (app_id, status, env, browser, version).

    [MOCK DATA - BEGIN]
      Returns a single hard-coded run item.
      Replace with DB/test-results query (with filters + pagination).
    [MOCK DATA - END]
    """
    items = [
        TestRunDTO(
            id="run_3c8f",
            app_id=filters.get("app_id") or "econet",
            suite="Checkout",
            status="FAILED",
            executed=120,
            passed=105,
            failed=15,
            blocked=0,
            flaky=3,
            duration_sec=1432,
            env="staging",
            browser="chrome",
            version="v2.3.1",
            started_at="2025-09-15T22:01:11Z",
            ended_at="2025-09-15T22:25:03Z",
        )
    ]
    total = 128
    total_pages = (total + per_page - 1) // per_page
    return Paginated[TestRunDTO](
        items=items,
        page=page,
        per_page=per_page,
        total=total,
        total_pages=total_pages,
    )


def get_run_detail(run_id: str):
    """
    Return detailed information about a single run.

    Args:
      run_id: str → unique run identifier.

    [MOCK DATA - BEGIN]
      Returns a hard-coded run detail.
      Replace with DB/test-results query for the given run_id.
    [MOCK DATA - END]
    """
    return RunDetailDTO(
        id=run_id,
        app_id="econet",
        suite="Checkout",
        status="FAILED",
        executed=120,
        passed=105,
        failed=15,
        blocked=0,
        flaky=3,
        duration_sec=1432,
        env="staging",
        browser="chrome",
        version="v2.3.1",
        started_at="2025-09-15T22:01:11Z",
        ended_at="2025-09-15T22:25:03Z",
        by="ci@pipeline",
        artifacts=[
            Artifact(type="report", url="https://ci/reports/run_3c8f"),
            Artifact(type="logs", url="https://ci/logs/run_3c8f"),
        ],
        by_status=[
            ByStatus(status="PASSED", count=105),
            ByStatus(status="FAILED", count=15),
            ByStatus(status="FLAKY", count=3),
            ByStatus(status="BLOCKED", count=0),
        ],
        top_failures=[
            TopFailure(
                test_id="TC-1842",
                name="checkout applies coupons",
                failures=3,
            )
        ],
    )


def list_run_results(run_id: str, page: int, per_page: int, status: str | None):
    """
    Return paginated test results for a given run.

    Args:
      run_id: str → unique run identifier.
      page/per_page: pagination controls.
      status: optional filter for result status.

    [MOCK DATA - BEGIN]
      Returns a single hard-coded result.
      Replace with DB/test-results query for results of run_id.
    [MOCK DATA - END]
    """
    items = [
        RunResultDTO(
            test_id="TC-1842",
            name="checkout applies coupons",
            status="FAILED",
            duration_sec=13.9,
            retries=1,
            error_message="Rounding mismatch at subtotal",
            screenshots=[],
            logs_url="https://ci/logs/run_3c8f#TC-1842",
        )
    ]
    total = 120
    total_pages = (total + per_page - 1) // per_page
    return Paginated[RunResultDTO](
        items=items,
        page=page,
        per_page=per_page,
        total=total,
        total_pages=total_pages,
    )