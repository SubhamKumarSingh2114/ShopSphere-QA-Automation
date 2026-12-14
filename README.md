# ShopSphere – Enterprise E-Commerce Platform & QA Automation Framework

A full-stack, production-style e-commerce application built with **FastAPI**, **React + Vite**, **PostgreSQL / SQLAlchemy + Alembic**, and an independent **PyTest + Selenium WebDriver + Postman** QA automation framework with **Docker** and **GitHub Actions CI/CD**.

## Live Production URLs

- **Frontend (Vercel)**: https://shop-sphere-qa-automation.vercel.app
- **Backend API (Render)**: https://shopsphere-api-ffzt.onrender.com
- **Backend Health Check**: https://shopsphere-api-ffzt.onrender.com/health (`database_dialect: postgresql`, `environment: production`)
- **Swagger API Documentation**: https://shopsphere-api-ffzt.onrender.com/docs
- **GitHub Repository**: https://github.com/SubhamKumarSingh2114/ShopSphere-QA-Automation

## System Architecture

- **Frontend (`frontend/`)**: React 18, Vite, React Router, responsive CSS.
- **Backend (`backend/`)**: Python 3.11+, FastAPI, SQLAlchemy 2.0, Alembic migrations, Pydantic v2, JWT (HS256) + bcrypt RBAC (`customer`, `admin`).
- **Database**: PostgreSQL 16 (Docker & CI) with SQLite fallback for local development without a local PostgreSQL server.
- **QA Automation (`qa-automation/`)**: Independent PyTest suite with `requests` API client, Selenium WebDriver Page Object Model (`pages/`), `pytest-html`, and `allure-pytest`.
- **Postman (`postman/`)**: Complete API collection (`ShopSphere_API_Collection.json`) + environment template (`ShopSphere_Environment.json`).
- **CI/CD (`.github/workflows/ci-cd.yml`)**: GitHub Actions pipeline with PostgreSQL service container, Alembic migrations, API + headless Chrome Selenium tests, and artifact uploads.

## Demo Accounts (Development Only)

| Role | Email | Password |
| :--- | :--- | :--- |
| **Admin** | `admin@shopsphere.com` | `Admin@12345` |
| **Customer 1** | `alice@shopsphere.com` | `Customer@123` |
| **Customer 2** | `bob@shopsphere.com` | `Customer@123` |
| **Customer 3** | `charlie@shopsphere.com` | `Customer@123` |

## Quick Start (Docker Compose)

```bash
docker compose up --build
```

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs

## Local Setup (Windows 11)

### 1. Backend
```powershell
cd backend
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m alembic upgrade head
.\venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### 2. Frontend
```powershell
cd frontend
npm.cmd install
npm.cmd run dev -- --port 5173
```

### 3. Run QA Automation Suite
```powershell
cd qa-automation
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pytest --alluredir=../reports/allure-results
```

HTML report is generated at `reports/test_report.html`.

## Known Limitations
- On Windows 11 systems with strict Application Control (WDAC), unsigned native Node addons such as `@rollup/rollup-win32-x64-msvc` may be blocked locally; Docker and GitHub Actions (Linux) run `vite build` and Selenium UI tests without this restriction.

## Production Deployment Guide (Supabase + Render + Vercel)

1. **Database (Supabase PostgreSQL)**:
   - Create a new project in Supabase.
   - Copy the PostgreSQL connection string (`Settings -> Database -> Connection string -> URI`) and append `?sslmode=require`.
2. **Backend (Render)**:
   - Push this repository to GitHub (`SubhamKumarSingh2114/ShopSphere-QA-Automation`).
   - In Render, choose **New -> Blueprint** and select this repository (it will read `render.yaml`).
   - Set `DATABASE_URL` to your Supabase PostgreSQL URI.
   - Render will install dependencies, run `alembic upgrade head`, start `gunicorn app.main:app -k uvicorn.workers.UvicornWorker`, and monitor `/health`.
3. **Frontend (Vercel)**:
   - Import the repository in Vercel with **Root Directory** set to `frontend`.
   - Set environment variable `VITE_API_BASE` to your Render backend URL (e.g., `https://shopsphere-api.onrender.com`).
   - Deploy (`frontend/vercel.json` handles SPA client-side routing).
   - Update `CORS_ORIGINS` on Render to include your Vercel production URL.
4. **Monitoring (GitHub Actions)**:
   - Set repository variables `BACKEND_URL` and `FRONTEND_URL` in GitHub (`Settings -> Secrets and variables -> Actions -> Variables`) to enable `.github/workflows/uptime-monitor.yml`.

