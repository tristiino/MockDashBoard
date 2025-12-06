# backend/services/jenkins_service.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Service functions for interacting with Jenkins.
#   Provides job status info via real Jenkins API calls or mock fallback.
#
# NOTES:
#   - Uses httpx.AsyncClient for async requests.
#   - Auth handled via user + API token from settings.
#   - Mock data returned if Jenkins URL/creds are missing.
# ──────────────────────────────────────────────────────────────────────────────

import httpx
from typing import Dict, Any, List
from backend.core.settings import settings


def _headers() -> Dict[str, str]:
    """
    Build request headers for Jenkins calls.
    Adds crumb header/value if configured.
    """
    h = {"Accept": "application/json"}
    if settings.JENKINS_CRUMB_HEADER and settings.JENKINS_CRUMB_VALUE:
        h[settings.JENKINS_CRUMB_HEADER] = settings.JENKINS_CRUMB_VALUE
    return h


async def list_jobs_status() -> List[Dict[str, Any]]:
    """
    Fetch job status from Jenkins.

    Flow:
      1. If no Jenkins creds are set → return mock data.
      2. Otherwise → fetch job status for all jobs listed in settings.JENKINS_JOBS.

    Returns:
      List of dicts with keys: job, lastBuild, result, timestamp, duration.
    """

    # [MOCK DATA - BEGIN]
    if (
        not settings.JENKINS_BASE_URL
        or not settings.JENKINS_USER
        or not settings.JENKINS_API_TOKEN
    ):
        # Temporary data for frontend testing
        return [
            {
                "job": "Yellowstone",
                "lastBuild": 101,
                "result": "SUCCESS",
                "timestamp": 1694959200000,
                "duration": 120000,
            },
            {
                "job": "Tromso",
                "lastBuild": 88,
                "result": "FAILURE",
                "timestamp": 1694955600000,
                "duration": 95000,
            },
            {
                "job": "BlueSif",
                "lastBuild": 54,
                "result": "SUCCESS",
                "timestamp": 1694952000000,
                "duration": 100000,
            },
            {
                "job": "GotA",
                "lastBuild": 73,
                "result": "ABORTED",
                "timestamp": 1694948400000,
                "duration": 45000,
            },
            {
                "job": "TVM",
                "lastBuild": 33,
                "result": None,  # still running
                "timestamp": 1694944800000,
                "duration": 0,
            },
        ]
    # [MOCK DATA - END]

    # [REAL API - TODO]
    # Replace mock above by calling Jenkins API for each configured job.
    # Ensure error handling and retries are added for production use.

    jobs = [j.strip() for j in settings.JENKINS_JOBS.split(",") if j.strip()]
    out: List[Dict[str, Any]] = []

    async with httpx.AsyncClient(
        base_url=settings.JENKINS_BASE_URL,
        auth=(settings.JENKINS_USER, settings.JENKINS_API_TOKEN),
        headers=_headers(),
        timeout=30,
    ) as c:
        for job in jobs:
            r = await c.get(
                f"/job/{job}/api/json?tree=name,lastBuild[number,result,timestamp,duration]"
            )
            r.raise_for_status()
            d = r.json()
            lb = d.get("lastBuild") or {}
            out.append(
                {
                    "job": d.get("name") or job,
                    "lastBuild": lb.get("number"),
                    "result": lb.get("result"),
                    "timestamp": lb.get("timestamp"),
                    "duration": lb.get("duration"),
                }
            )
    return out