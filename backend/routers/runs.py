# backend/routers/runs.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Router for test run–related endpoints.
#   Provides paginated listings of runs, run details, and run results.
#
# NOTES:
#   - Relies on backend/services/runs_service.py for actual data fetching.
#   - Service functions may currently return mock data; replace with DB/API calls.
# ──────────────────────────────────────────────────────────────────────────────

from fastapi import APIRouter, Query
from backend.schemas.common import Paginated
from backend.schemas.runs import TestRunDTO, RunDetailDTO, RunResultDTO
from backend.services.runs_service import list_runs, get_run_detail, list_run_results

# Router with prefix and tag for OpenAPI grouping
router = APIRouter(prefix="/api/v1/runs", tags=["runs"])


@router.get("", response_model=Paginated[TestRunDTO])
def runs(
    app_id: str | None = None,
    page: int = 1,
    per_page: int = 25,
    status: str | None = Query(None),
    env: str | None = Query(None),
    browser: str | None = Query(None),
    version: str | None = Query(None),
):
    """
    GET /api/v1/runs
    Returns a paginated list of test runs, with optional filters.

    Args:
      app_id: optional → filter by app.
      page/per_page: pagination controls.
      status/env/browser/version: optional filters.

    [REAL API - TODO]:
      Ensure list_runs() integrates with DB/test results service
      instead of returning mock/static data.
    """
    return list_runs(
        page=page,
        per_page=per_page,
        app_id=app_id,
        status=status,
        env=env,
        browser=browser,
        version=version,
    )


@router.get("/{run_id}", response_model=RunDetailDTO)
def run_detail(run_id: str):
    """
    GET /api/v1/runs/{run_id}
    Returns detailed information about a single run.

    Args:
      run_id: str → unique run identifier.

    [REAL API - TODO]:
      Ensure get_run_detail() pulls full details from DB/test results service.
    """
    return get_run_detail(run_id)


@router.get("/{run_id}/results", response_model=Paginated[RunResultDTO])
def run_results(
    run_id: str,
    page: int = 1,
    per_page: int = 25,
    status: str | None = Query(None),
):
    """
    GET /api/v1/runs/{run_id}/results
    Returns paginated results for a given run.

    Args:
      run_id: str → unique run identifier.
      page/per_page: pagination controls.
      status: optional → filter by result status.

    [REAL API - TODO]:
      Ensure list_run_results() integrates with DB/test results service
      instead of returning mock/static data.
    """
    return list_run_results(run_id, page, per_page, status)