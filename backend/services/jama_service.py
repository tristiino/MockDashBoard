# backend/services/jama_service.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Service functions for interacting with Jama.
#   Provides requirements metadata either via real API calls or mock fallback.
#
# NOTES:
#   - Uses httpx.AsyncClient for async requests.
#   - Auth type controlled via settings (pat | basic).
#   - Mock data is returned if creds/base URL are missing.
# ──────────────────────────────────────────────────────────────────────────────

import httpx
from typing import Dict, Any, List
from backend.core.settings import settings


def _headers() -> Dict[str, str]:
    """
    Construct base request headers for Jama API.
    Adds Authorization if PAT is configured.
    """
    h = {"Accept": "application/json"}
    if settings.JAMA_AUTH_TYPE == "pat" and settings.JAMA_PAT:
        h["Authorization"] = f"Bearer {settings.JAMA_PAT}"
    return h


async def _client() -> httpx.AsyncClient:
    """
    Create a configured async HTTP client for Jama requests.
    Supports basic auth if selected in settings.
    """
    auth = None
    if settings.JAMA_AUTH_TYPE == "basic":
        auth = (settings.JAMA_USER, settings.JAMA_PASSWORD)
    return httpx.AsyncClient(
        base_url=settings.JAMA_BASE_URL,
        headers=_headers(),
        auth=auth,
        timeout=30,
    )


async def list_requirements(project_keys: List[str]) -> List[Dict[str, Any]]:
    """
    Fetch requirements for given project keys.

    Flow:
      1. If no Jama base URL or credentials → return mock requirements.
      2. Otherwise → fetch from Jama API for each project.

    Args:
      project_keys: list of project identifiers (e.g., ENG, QA).

    Returns:
      List of requirement dicts with keys: key, name, status, lastModified.
    """

    # [MOCK DATA - BEGIN]
    if not settings.JAMA_BASE_URL or (
        settings.JAMA_AUTH_TYPE == "pat" and not settings.JAMA_PAT
    ):
        # Temporary data for development/demo
        return [
            {
                "key": "ENG",
                "name": "Login flow requirement",
                "status": "Approved",
                "lastModified": "2023-08-15T12:00:00Z",
            },
            {
                "key": "QA",
                "name": "Regression test coverage",
                "status": "Draft",
                "lastModified": "2023-08-16T09:30:00Z",
            },
            {
                "key": "ENG",
                "name": "Error logging requirement",
                "status": "In Review",
                "lastModified": "2023-08-17T14:45:00Z",
            },
            {
                "key": "QA",
                "name": "Mobile app test plan",
                "status": "Approved",
                "lastModified": "2023-08-18T08:10:00Z",
            },
        ]
    # [MOCK DATA - END]

    # [REAL API - TODO]
    # Replace with actual Jama API integration:
    # - Handle pagination if API returns partial sets.
    # - Normalize fields to a consistent schema.

    out: List[Dict[str, Any]] = []
    async with await _client() as c:
        for key in project_keys:
            r = await c.get(f"/items?project={key}&type=REQUIREMENT")
            r.raise_for_status()
            payload = r.json()
            items = payload.get("data") or payload.get("items") or []
            for it in items:
                out.append(
                    {
                        "key": key,
                        "name": it.get("fields", {}).get("name") or it.get("name"),
                        "status": it.get("fields", {}).get("status") or it.get("status"),
                        "lastModified": it.get("modifiedDate") or it.get("updated"),
                    }
                )
    return out