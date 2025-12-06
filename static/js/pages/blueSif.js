// static/js/bluesif.js
// ──────────────────────────────────────────────────────────────────────────────
// PURPOSE:
//   Frontend script for the Bluesif dashboard page.
//   Fetches Jenkins trend data and renders it as a Chart.js line chart.
//
// NOTES:
//   - BASE URL comes from config.js (window.__API_BASE__) or defaults to /api.
//   - Backend currently may return mock trend data until Jenkins integration is live.
//   - normalizeTrend() handles different backend response shapes (labels+datasets,
//     labels+series, or {x,y} point arrays).
// ──────────────────────────────────────────────────────────────────────────────

document.addEventListener("DOMContentLoaded", async () => {
  /**
   * Render a line chart into a <canvas> by ID.
   * @param {string} canvasId - ID of the canvas element.
   * @param {Array<string>} labels - X-axis labels.
   * @param {Array<Object>} datasets - Array of { label, data }.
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
   * Normalize trend payloads into { labels, series }.
   * Accepts multiple shapes depending on backend version.
   */
  function normalizeTrend(data) {
    if (Array.isArray(data?.labels) && Array.isArray(data?.datasets))
      return { labels: data.labels, series: data.datasets };
    if (Array.isArray(data?.labels) && Array.isArray(data?.series))
      return { labels: data.labels, series: data.series };
    if (Array.isArray(data))
      return { labels: data.map(p => p.x), series: [{ label: "Series", data: data.map(p => p.y) }] };
    return { labels: [], series: [] };
  }

  // API base URL (from config.js or default)
  const BASE = window.__API_BASE__ || "/api";

  /**
   * Fetch JSON from API with optional query params.
   */
  async function getJSON(path, params = null) {
    const url = new URL(`${BASE}${path}`);
    if (params) {
      Object.entries(params).forEach(([k, v]) => {
        if (v != null) url.searchParams.set(k, v);
      });
    }
    const res = await fetch(url, { headers: { "Accept": "application/json" }, mode: "cors" });
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
    return res.json();
  }

  try {
    // Fetch Jenkins trend for Bluesif (30 days by default)
    // [REAL API - TODO]: replace mock with live Jenkins trend once backend integrates.
    const trend = await getJSON("/bluesif/jenkins/trend", { days: 30 });
    const { labels, series } = normalizeTrend(trend);

    // Render chart
    drawLineChart("jenkinsChart", labels, series);
  } catch (e) {
    console.error("bluesif Jenkins trend error:", e);
  }
});