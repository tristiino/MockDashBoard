// static/js/api.js
// ──────────────────────────────────────────────────────────────────────────────
// PURPOSE:
//   Frontend API client for the Test Dashboard.
//   Wraps fetch() calls into JSON-returning helpers for each app.
//
// NOTES:
//   - BASE_URL is injected by config.js (window.__API_BASE__) or defaults to /api.
//   - Each app (econet, contractor, etc.) exposes standardized endpoints:
//       - getKPIs()   → /<app>/kpis
//       - getTrend()  → /<app>/trend
//       - getTable()  → /<app>/table
//   - Errors: non-2xx responses throw with status + body text.
// ──────────────────────────────────────────────────────────────────────────────

(() => {
  // Base URL (set in config.js or fallback to /api)
  const BASE_URL = window.__API_BASE__ || "/api";

  // Convert fetch Response → JSON or throw with details
  async function toJSON(res) {
    if (!res.ok) {
      let body = "";
      try { body = await res.text(); } catch {}
      throw new Error(`HTTP ${res.status} ${res.statusText} — ${body}`);
    }
    return res.json();
  }

  // Generic request builder
  function request(path, { method = "GET", headers = {}, body = null, params = null } = {}) {
    const url = new URL(`${BASE_URL}${path}`);
    if (params && typeof params === "object") {
      Object.entries(params).forEach(([k, v]) => {
        if (v !== undefined && v !== null) url.searchParams.set(k, v);
      });
    }
    return fetch(url.toString(), {
      method,
      headers: { "Accept": "application/json", ...headers },
      body,
      credentials: "omit",
      mode: "cors", // backend may run on a different origin
    });
  }

  // ───────────────────────────────
  // ECONET ENDPOINTS
  // ───────────────────────────────
  const econet = {
    getKPIs() { return request("/econet/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/econet/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/econet/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // CONTRACTOR ENDPOINTS
  // ───────────────────────────────
  const contractor = {
    getKPIs() { return request("/contractor/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/contractor/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/contractor/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // FRIEDRICH ENDPOINTS
  // ───────────────────────────────
  const friedrich = {
    getKPIs() { return request("/friedrich/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/friedrich/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/friedrich/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // GEN5 ENDPOINTS
  // ───────────────────────────────
  const gen5 = {
    getKPIs() { return request("/gen5/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/gen5/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/gen5/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // SINGLE THERMOSTAT ENDPOINTS
  // ───────────────────────────────
  const singleThermo = {
    getKPIs() { return request("/singlethermo/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/singlethermo/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/singlethermo/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // TRITON ENDPOINTS
  // ───────────────────────────────
  const triton = {
    getKPIs() { return request("/triton/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/triton/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/triton/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // GLADIATOR ENDPOINTS
  // ───────────────────────────────
  const gladiator = {
    getKPIs() { return request("/gladiator/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/gladiator/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/gladiator/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // IKONIC ENDPOINTS
  // ───────────────────────────────
  const ikonic = {
    getKPIs() { return request("/ikonic/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/ikonic/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/ikonic/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // YELLOWSTONE ENDPOINTS
  // ───────────────────────────────
  const yellowstone = {
    getKPIs() { return request("/yellowstone/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/yellowstone/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/yellowstone/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // ZONE THERMOSTAT ENDPOINTS
  // ───────────────────────────────
  const zonethermo = {
    getKPIs() { return request("/zonethermo/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/zonethermo/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/zonethermo/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // BLUESIF ENDPOINTS
  // ───────────────────────────────
  const bluesif = {
    getKPIs() { return request("/bluesif/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/bluesif/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/bluesif/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // GOTA ENDPOINTS
  // ───────────────────────────────
  const gota = {
    getKPIs() { return request("/gota/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/gota/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/gota/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // TROMSO ENDPOINTS
  // ───────────────────────────────
  const tromso = {
    getKPIs() { return request("/tromso/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/tromso/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/tromso/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // TVM ENDPOINTS
  // ───────────────────────────────
  const tvm = {
    getKPIs() { return request("/tvm/kpis").then(toJSON); },
    getTrend(params = { days: 30 }) { return request("/tvm/trend", { params }).then(toJSON); },
    getTable(params = {}) { return request("/tvm/table", { params }).then(toJSON); },
  };

  // ───────────────────────────────
  // Export API namespaces globally
  // ───────────────────────────────
  window.API = {
    econet,
    contractor,
    friedrich,
    gen5,
    singleThermo,
    triton,
    gladiator,
    ikonic,
    yellowstone,
    zonethermo,
    bluesif,
    gota,
    tromso,
    tvm,
  };
})();