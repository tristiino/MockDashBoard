# Test Execution Dashboard (Mock Data Showcase)

A modern, responsive dashboard designed to visualize test execution metrics across multiple applications. This project demonstrates a decoupled architecture where the comprehensive frontend connects to a flexible backend that currently serves **mock data**.

This design allows for rapid UI development and stability testing without relying on live, potentially flaky external data sources.

## 🚀 Why Mock Data?

This project was built with a clear separation of concerns in mind:

1.  **Frontend (Flask + Jinja2 + Chart.js)**: Focuses purely on presentation and user experience. It knows *how* to display data (charts, tables, trends) but not *where* it comes from.
2.  **Backend (FastAPI)**: Defines a strict API contract (e.g., `GET /api/econet/trend`). Currently, it returns realistic **mock JSON data**.
3.  **Future-Proofing**: Because the API contract is stable, switching to real data (LIVE database or Jenkins/JAMA API) only requires updating the backend logic. **No frontend code changes are needed.**

## ✨ Features

*   **clean & Modern UI**: Reusable components, responsive grid layouts, and professional styling.
*   **Interactive Charts**: Time-series trend lines and bar charts using Chart.js.
*   **Decoupled Architecture**: Frontend and Backend run as separate services, simulating a real microservices environment.
*   **Multi-App Support**: Distinct dashboards for different products (EcoNet, Contractor, Friedrich, etc.).

---

## 🛠️ Quick Start Guide

Follow these simple steps to get the app running locally and seeing the charts.

### 1. Prerequisites
*   **Python 3.10+**
*   **Git**

### 2. Setup (Run once)
```bash
# Clone the repository
git clone <your-repo-url>
cd DashboardMock

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the Application
You need **two terminal windows** running simultaneously (one for the Backend API, one for the Frontend).

**Terminal 1: Backend (API Service)**
*Serves the mock JSON data on port 8000*
```bash
source .venv/bin/activate
uvicorn backend.main:app --reload --port 8000
```

**Terminal 2: Frontend (UI Server)**
*Serves the HTML pages on port 5001*
```bash
source .venv/bin/activate
python app.py
```

### 4. View the Dashboard
Once both terminals are running, open your browser to:

👉 **[http://localhost:5001](http://localhost:5001)**

Explore the different application dashboards to see the mock data in action:

*   **EcoNet**: [http://localhost:5001/apps/econet](http://localhost:5001/apps/econet)
*   **Contractor**: [http://localhost:5001/apps/contractor](http://localhost:5001/apps/contractor)
*   **Friedrich**: [http://localhost:5001/apps/friedrich](http://localhost:5001/apps/friedrich)

---

## 📂 Project Structure

```
DashboardMock/
├── backend/            # FastAPI App (The API Source)
│   ├── main.py         # API Entry point
│   └── routers/        # API Endpoints (returns MOCK data)
├── static/             # CSS, JS, and Images
│   ├── js/api.js       # Frontend API Client (fetches from backend)
│   └── js/pages/       # Page-specific chart logic
├── templates/          # HTML Templates (Jinja2)
├── app.py              # Flask Frontend Server
└── requirements.txt    # Python Dependencies
```

## 🔌 API Strategy (Mock -> Real)

The current setup uses **Mock First** development.

*   **Current State**: `GET /api/econet/trend` returns a static JSON array simulating last 30 days of text executions.
*   **Production State**: The same endpoint will query a PostgreSQL database.
*   **Benefit**: The Frontend (Chart.js) never breaks when backend logic changes, as long as the JSON structure (the contract) remains consistent.
