# backend/routers/meta.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Router for metadata endpoints (apps, environments, browsers, suites, versions).
#   Provides supporting data used to populate dropdowns, filters, etc.
#
# NOTES:
#   - Relies on backend/services/meta_service.py for the actual data sources.
#   - Service functions may currently return mock data; replace with DB/API calls.
# ──────────────────────────────────────────────────────────────────────────────

from fastapi import APIRouter, Query
from typing import List
from backend.schemas.meta import AppMeta
from backend.services.meta_service import (
    list_apps,
    list_envs,
    list_browsers,
    list_suites,
    list_versions,
)

# Router with prefix and tag for OpenAPI grouping
router = APIRouter(prefix="/api/v1/meta", tags=["meta"])


@router.get("/apps", response_model=List[AppMeta])
def apps():
    """
    GET /api/v1/meta/apps
    Returns metadata for available apps.

    [REAL API - TODO]:
      - Ensure list_apps() pulls from DB or config service
        rather than mock/static values.
    """
    return list_apps()


@router.get("/envs", response_model=List[str])
def envs():
    """
    GET /api/v1/meta/envs
    Returns a list of supported environments (e.g., dev, staging, prod).

    [REAL API - TODO]:
      Replace list_envs() mock/static data with DB/API-backed values.
    """
    return list_envs()


@router.get("/browsers", response_model=List[str])
def browsers():
    """
    GET /api/v1/meta/browsers
    Returns a list of supported browsers.

    [REAL API - TODO]:
      Replace list_browsers() mock/static data with real source of truth.
    """
    return list_browsers()


@router.get("/suites", response_model=List[str])
def suites(app_id: str = Query(...)):
    """
    GET /api/v1/meta/suites
    Returns test suites for a given app.

    Args:
      app_id: str → required, identifies the app.

    [REAL API - TODO]:
      Ensure list_suites() fetches from DB/test management tool.
    """
    return list_suites(app_id)


@router.get("/versions", response_model=List[str])
def versions(app_id: str = Query(...)):
    """
    GET /api/v1/meta/versions
    Returns available versions for a given app.

    Args:
      app_id: str → required, identifies the app.

    [REAL API - TODO]:
      Ensure list_versions() fetches from DB/release management tool.
    """
    return list_versions(app_id)