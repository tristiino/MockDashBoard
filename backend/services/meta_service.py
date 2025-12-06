# backend/services/meta_service.py
# ──────────────────────────────────────────────────────────────────────────────
# PURPOSE:
#   Service layer for metadata endpoints (apps, envs, browsers, suites, versions).
#   Currently returns static/mock values for frontend use.
#
# NOTES:
#   - Replace mock lists with queries to DB/config services when ready.
#   - Shapes are aligned with backend/schemas/meta.py definitions.
# ──────────────────────────────────────────────────────────────────────────────

from backend.schemas.meta import AppMeta


def list_apps():
    """
    Returns a list of apps (id + display name).

    [MOCK DATA - BEGIN]
      Static list of known apps.
      Replace with DB/config service query when integrating.
    [MOCK DATA - END]
    """
    return [
        AppMeta(id="econet", name="EcoNet"),
        AppMeta(id="contractor", name="Contractor"),
        AppMeta(id="friedrich", name="Friedrich"),
        AppMeta(id="tvm", name="TVM"),
    ]


def list_envs():
    """
    Returns a list of environments.

    [MOCK DATA - BEGIN]
      Static values; adjust or fetch from env/config store later.
    [MOCK DATA - END]
    """
    return ["dev", "qa", "staging", "prod"]


def list_browsers():
    """
    Returns a list of supported browsers.

    [MOCK DATA - BEGIN]
      Hard-coded list; replace with source of truth if needed.
    [MOCK DATA - END]
    """
    return ["chrome", "firefox", "safari", "edge"]


def list_suites(app_id: str):
    """
    Returns test suites for a given app.

    Args:
      app_id: str → app identifier.

    [MOCK DATA - BEGIN]
      Always returns the same set; expand to app-specific DB lookup later.
    [MOCK DATA - END]
    """
    return ["Checkout", "Auth", "Profile"]


def list_versions(app_id: str):
    """
    Returns available versions for a given app.

    Args:
      app_id: str → app identifier.

    [MOCK DATA - BEGIN]
      Static values; replace with release management integration.
    [MOCK DATA - END]
    """
    return ["v2.3.1", "v2.3.0", "v2.2.5"]