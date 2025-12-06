// static/js/config.js
// ──────────────────────────────────────────────────────────────────────────────
// PURPOSE:
//   Global config for frontend → backend API calls.
//   Sets the FastAPI origin and optional headers.
//
// HOW TO USE:
//   - For local dev, point to your running FastAPI (e.g. http://127.0.0.1:8000).
//   - For deployed environments (EC2/RDS/etc.), set the full origin.
//   - Update headers once you have real auth/keys.
// ──────────────────────────────────────────────────────────────────────────────

// Backend API base URL
window.__API_BASE__ = "http://127.0.0.1:8000/api";   // dev local

// Optional headers (set when auth creds are available)
window.__API_HEADERS__ = {
  // Authorization: "Bearer <TOKEN>",
  // "X-API-Key": "<KEY>",
};