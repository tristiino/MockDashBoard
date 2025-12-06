// static/js/contractor.js
// ──────────────────────────────────────────────────────────────────────────────
/* PURPOSE:
   Script for the Contractor dashboard page.
   - Fetches JAMA and Jenkins trend/table data from the backend.
   - Normalizes payload shapes and renders a Chart.js line chart.
   - Fills HTML tables by matching card titles to locate <tbody>.

   NOTES:
   - API base URL is provided by config.js (window.__API_BASE__) or defaults to /api.
   - Until real integrations are live, backend may return MOCK data via compat routes.
   - Keep IDs/classes in HTML in sync with selectors used here (e.g., #jamaChart).
*/
// ──────────────────────────────────────────────────────────────────────────────

document.addEventListener("DOMContentLoaded", async () => {
  // -------- helpers: DOM & formatting --------
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const pad = (n) => String(n).padStart(2, "0");
  const fmtDate = (iso) => {
    if (!iso) return "—";
    const d = new Date(iso);
    if (Number.isNaN(d.getTime())) return iso;
    return `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  };

  /**
   * Find the <tbody> inside the first .card whose <h2.card-title>
   * contains a given text (case-insensitive).
   */
  function findTbodyByCardTitle(titleText) {
    for (const card of $$(".card")) {
      const h2 = $("h2.card-title", card);
      if (h2 && h2.textContent.trim().toLowerCase().includes(titleText.toLowerCase())) {
        const tbody = $("table tbody", card);
        if (tbody) return tbody;
      }
    }
    return null;
  }

  /**
   * Normalize trend payloads into a consistent { labels, series } shape.
   * Accepts:
   *   - { labels, series }
   *   - { labels, datasets }
   *   - [{ x, y }, ...] with configurable keys
   */
  function normalizeTrend(data, { xKey = "label", yKey = "value" } = {}) {
    if (Array.isArray(data?.labels) && Array.isArray(data?.series)) {
      return { labels: data.labels, series: data.series };
    }
    if (Array.isArray(data?.labels) && Array.isArray(data?.datasets)) {
      return { labels: data.labels, series: data.datasets };
    }
    if (Array.isArray(data) && data.length && data[0][xKey] !== undefined) {
      return {
        labels: data.map(p => p[xKey]),
        series: [{ label: "Series", data: data.map(p => p[yKey]) }],
      };
    }
    return { labels: [], series: [] };
  }

  /**
   * Render a simple Chart.js line chart into a <canvas> by ID.
   */
  function drawLineChart(canvasId, labels, datasets) {
    const ctx = document.getElementById(canvasId)?.getContext("2d");
    if (!ctx) return;
    return new Chart(ctx, {
      type: "line",
      data: { labels, datasets: datasets.map(ds => ({
        label: ds.label || "Series",
        data: ds.data || [],
        tension: 0.3,
        pointRadius: 2,
        borderWidth: 2,
        fill: false,
      })) },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { position: "bottom" } },
        scales: { y: { beginAtZero: true, ticks: { precision: 0 } } },
      },
    });
  }

  // -------- fetch helper --------
  const BASE = window.__API_BASE__ || "/api";
  async function getJSON(path, params=null) {
    const url = new URL(`${BASE}${path}`);
    if (params) Object.entries(params).forEach(([k,v]) => (v!=null) && url.searchParams.set(k, v));
    const res = await fetch(url, { headers: { "Accept":"application/json" }, mode: "cors" });
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
    return res.json();
  }

  // -------- 1) JAMA chart --------
  try {
    // [REAL API - TODO]: Once the Jama service is live, this path will return real data.
    const jamaTrend = await getJSON("/contractor/jama/trend");
    const norm = normalizeTrend(jamaTrend);
    // expects <canvas id="jamaChart"> in your Contractor page (same as Econet)
    drawLineChart("jamaChart", norm.labels, norm.series);
  } catch (e) {
    console.error("Contractor JAMA trend error:", e);
  }

  // -------- 2) Jenkins chart --------
  try {
    // [REAL API - TODO]: Once Jenkins integration is live, this path will return real data.
    const jkTrend = await getJSON("/contractor/jenkins/trend");
    const norm = normalizeTrend(jkTrend);
    // expects <canvas id="jenkinsChart">
    drawLineChart("jenkinsChart", norm.labels, norm.series);
  } catch (e) {
    console.error("Contractor Jenkins trend error:", e);
  }

  // -------- 3) JAMA table --------
  try {
    // [REAL API - TODO]: Swap to live Jama summary rows when backend is wired.
    const rows = await getJSON("/contractor/jama/table");
    const tbody = findTbodyByCardTitle("JAMA Results");
    if (tbody) {
      tbody.innerHTML = (rows || []).map(r => `
        <tr>
          <td>${r.release_id ?? ""}</td>
          <td class="${pctClass(r.ios_pct)}">
            ${linkOrText(r.ios_href, pctFmt(r.ios_pct))}
          </td>
          <td class="${pctClass(r.android_pct)}">
            ${linkOrText(r.android_href, pctFmt(r.android_pct))}
          </td>
        </tr>
      `).join("");
    }
  } catch (e) {
    console.error("Contractor JAMA table error:", e);
  }

  // -------- 4) Jenkins table --------
  try {
    // [REAL API - TODO]: Swap to live Jenkins build rows when backend is wired.
    const rows = await getJSON("/contractor/jenkins/table");
    const tbody = findTbodyByCardTitle("Jenkins Builds");
    if (tbody) {
      tbody.innerHTML = (rows || []).map(r => `
        <tr>
          <td>${fmtDate(r.updated_at)}</td>
          <td class="${pctClass(r.android_pct)}">${pctFmt(r.android_pct)}</td>
          <td class="${pctClass(r.ios_pct)}">${pctFmt(r.ios_pct)}</td>
          <td>${linkCell(r.report_href, "View Report")}</td>
          <td>${linkCell(r.public_href, "View Report")}</td>
        </tr>
      `).join("");
    }
  } catch (e) {
    console.error("Contractor Jenkins table error:", e);
  }

  // -------- helpers for % + links --------
  function pctFmt(v) {
    if (v == null || Number.isNaN(Number(v))) return "";
    const n = Number(v);
    return `${n.toFixed(2)}%`;
  }
  function pctClass(v) {
    if (v == null || Number.isNaN(Number(v))) return "";
    const n = Number(v);
    if (n >= 85) return "status-pass";
    if (n >= 50) return "status-warn";
    return "status-fail";
  }
  function linkOrText(href, text) {
    if (!href) return text ?? "";
    return `<a href="${href}" target="_blank" rel="noopener">${text ?? "View"}</a>`;
  }
  function linkCell(href, label="View") {
    if (!href) return "";
    return `<a href="${href}" target="_blank" rel="noopener">${label}</a>`;
  }
});