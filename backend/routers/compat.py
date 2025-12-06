# backend/routers/compat.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Legacy compatibility router so existing pages keep working.
#   Currently serves MOCK data in the same shape your frontend expects.
#
# NOTES:
#   - Replace MOCK helpers with real Jenkins/Jama API calls when ready.
#   - Shapes returned are aligned to existing normalizeTrend + table renderers.
# ──────────────────────────────────────────────────────────────────────────────

from datetime import datetime, timedelta
from typing import Dict, List, Any
from fastapi import APIRouter, Query

router = APIRouter()

# ───────────────────────────────
# Helpers: deterministic mock data
# [MOCK DATA - BEGIN]
# These functions generate repeatable, fake data sets
# so that charts/tables render consistently in dev.
# Replace them with real DB/API queries when integrating.
# ───────────────────────────────

def _iso_days(n: int) -> List[str]:
    """Generate a list of ISO date strings for the past `n` days."""
    base = datetime.utcnow().date()
    return [(base - timedelta(days=i)).isoformat() for i in range(n - 1, -1, -1)]

def _seed(app: str, provider: str) -> int:
    """Create a simple deterministic seed based on app+provider names."""
    return (sum(map(ord, (app + provider))) % 7) + 3

def _trend_series(days: int, seed: int) -> Dict[str, List[int]]:
    """Produce fake trend series (passed/failed/skipped) with simple math."""
    passed  = [((i * 3 + 10 + seed) % 25) + 5 for i in range(days)]
    failed  = [((i * 2 +  4 + seed) % 7) for i in range(days)]
    skipped = [((i * 1 +  2 + seed) % 5) for i in range(days)]
    return {"passed": passed, "failed": failed, "skipped": skipped}

def _jenkins_rows(rows: int, app: str, seed: int) -> List[Dict[str, Any]]:
    """Fake Jenkins build rows with timestamps and percentages."""
    out: List[Dict[str, Any]] = []
    now = datetime.utcnow()
    for i in range(rows):
        total = 20 + (i + seed) % 10
        failed = (i * 2 + seed) % 6
        skipped = (i + seed) % 3
        passed = total - failed - skipped
        android = round(100 * passed / total)
        ios = max(0, min(100, android - ((i + seed) % 5)))
        out.append({
            "updated_at": (now - timedelta(hours=i * 6)).strftime("%Y-%m-%d"),
            "android_pct": android,
            "ios_pct": ios,
            "report_href": f"https://reports.example.com/{app}/{i+1}",
            "public_href": f"https://jenkins.example.com/job/{app}/{i+1}/"
        })
    return out

def _jama_rows(rows: int, app: str, seed: int) -> List[Dict[str, Any]]:
    """Fake Jama release summary rows (iOS/Android % by release)."""
    out: List[Dict[str, Any]] = []
    for i in range(rows):
        rel = f"3.{15 - i}"
        ios = 70 + ((i + seed) % 25)
        android = 68 + ((i * 3 + seed) % 25)
        out.append({
            "release_id": rel,
            "ios_pct": ios,
            "android_pct": android,
            "ios_href": f"https://jama.example.com/{app}/ios/{rel}",
            "android_href": f"https://jama.example.com/{app}/android/{rel}",
        })
    return out

# [MOCK DATA - END]
# ───────────────────────────────


# ───────────────────────────────
# Legacy Endpoints (mock-backed)
# ───────────────────────────────

@router.get("/{app}/{provider}/trend")
def legacy_trend(
    app: str,
    provider: str,
    days: int = Query(30, ge=1, le=90)
) -> Dict[str, Any]:
    """
    Trend endpoint (mock).
    Returns the exact shape your current `normalizeTrend` expects:

    {
      "labels": [...],
      "datasets": [
        {"label": "Passed",  "data": [...]},
        {"label": "Failed",  "data": [...]},
        {"label": "Skipped", "data": [...]}
      ]
    }

    [REAL API - TODO]:
      - Fetch Jenkins/Jama trend data from DB or live API.
      - Replace _trend_series/_iso_days calls with real results.
    """
    seed = _seed(app, provider)
    series = _trend_series(days, seed)
    labels = _iso_days(days)

    return {
        "labels": labels,
        "datasets": [
            {"label": "Passed",  "data": series["passed"]},
            {"label": "Failed",  "data": series["failed"]},
            {"label": "Skipped", "data": series["skipped"]},
        ],
    }


@router.get("/{app}/{provider}/table")
def legacy_table(
    app: str,
    provider: str,
    rows: int = Query(8, ge=1, le=50)
) -> List[Dict[str, Any]]:
    """
    Table endpoint (mock).
    - Jenkins → rows for the 'Jenkins Builds' table
    - Jama    → rows for the 'Jama Release Summary' table

    [REAL API - TODO]:
      - Fetch latest build or release summaries from Jenkins/Jama APIs.
      - Replace _jenkins_rows/_jama_rows with those results.
    """
    seed = _seed(app, provider)
    if provider.lower() == "jenkins":
        return _jenkins_rows(rows, app, seed)
    # Default to Jama-style if not Jenkins
    return _jama_rows(rows, app, seed)