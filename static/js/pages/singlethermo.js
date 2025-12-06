// static/js/singleThermo.js
// ──────────────────────────────────────────────────────────────────────────────
/* PURPOSE:
   Script for the Single Thermostat dashboard page.
   - Fetches Jenkins trend data and renders a Chart.js line chart.

   NOTES:
   - API base URL is provided by config.js (window.__API_BASE__) or defaults to /api.
   - Until real integrations are live, backend may return MOCK data via compat routes.
   - HTML must include <canvas id="jenkinsChart"> to match this script.
*/
// ──────────────────────────────────────────────────────────────────────────────

document.addEventListener("DOMContentLoaded", async () => {
  /**
   * Render a Chart.js line chart into a <canvas> by ID.
   */
  function drawLineChart(canvasId, labels, datasets) {
    const ctx = document.getElementById(canvasId)?.getContext("2d");
    if (!ctx) return;
    return new Chart(ctx, {
      type: "line",
      data: {
        labels,
        datasets: datasets.map(ds => ({
          label: ds.label || "Series",
          data: ds.data || [],
          tension: 0.3,
          pointRadius: 2,
          borderWidth: 2,
          fill: false,
        })),
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { position: "bottom" } },
        scales: { y: { beginAtZero: true, ticks: { precision: 0 } } },
      },
    });
  }

  /**
   * Normalize common backend shapes into { labels, series }.
   * Handles:
   *   - { labels, datasets }
   *   - { labels, series }
   *   - [{ x, y }, ...]
   */
  function normalizeTrend(data) {
    if (Array.isArray(data?.labels) && Array.isArray(data?.datasets)) {
      return { labels: data.labels, series: data.datasets };
    }
    if (Array.isArray(data?.labels) && Array.isArray(data?.series)) {
      return { labels: data.labels, series: data.series };
    }
    if (Array.isArray(data)) { // shape: [{x,y}, ...]
      return { labels: data.map(p => p.x), series: [{ label: "Series", data: data.map(p => p.y) }] };
    }
    return { labels: [], series: [] };
  }

  // ---- fetch helper ----
  const BASE = window.__API_BASE__ || "/api";
  async function getJSON(path, params = null) {
    const url = new URL(`${BASE}${path}`);
    if (params) Object.entries(params).forEach(([k, v]) => (v != null) && url.searchParams.set(k, v));
    const res = await fetch(url, { headers: { "Accept": "application/json" }, mode: "cors" });
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
    return res.json();
  }

  // ---- single chart: Jenkins trend for Single Thermostat ----
  try {
    // [REAL API - TODO]: once Jenkins integration is live, backend returns real values here.
    const trend = await getJSON("/singleThermo/jenkins/trend", { days: 30 });
    const { labels, series } = normalizeTrend(trend);
    drawLineChart("jenkinsChart", labels, series); // requires <canvas id="jenkinsChart">
  } catch (e) {
    console.error("Single Thermostat Jenkins trend error:", e);
  }
});