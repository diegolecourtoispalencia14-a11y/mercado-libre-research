# Mercado Libre E-Commerce Intelligence & Unit Economics Platform

Full-stack product research, price-gap detection ("Blue Ocean" scanner), and automated margin-modeling platform built for Latin American e-commerce operators.

> **Live Portfolio & Interactive Demos:** [diego-lecourtois-portfolio.vercel.app](https://diego-lecourtois-portfolio.vercel.app)

---

## Key Capabilities

- **Real-Time "Blue Ocean" Market Gap Detection:** Scans active Mercado Libre listings and scores underserved price bands (0–10 opportunity score) where buyer demand exists with weak competitor density.
- **Autonomous 24/7 Opportunity Radar:** Background scanner monitoring target product verticals and computing **Maximum Allowable Supplier Cost** to preserve a **≥30% net margin floor** after marketplace commissions (~17.5%), mandatory free shipping, and tax withholdings.
- **Interactive Unit Economics Simulator:** Live margin calculator with visual health thresholds (`net profit`, `margin %`, commission & logistics deductions) and side-by-side SKU comparator.
- **Automated Executive Reporting:** One-click **CSV** and **PDF** executive market briefs (`generate_pdf_manual.py`, `generate_blueprints.py`).
- **Production Security Controls:** Environment-isolated credentials, 8-hour session tokens, sliding anti-brute-force lockouts (5 failed attempts → 60s block), and Docker/Nginx production deployment configuration (see `SECURITY.md`).

---

## Architecture & Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend API & Workers** | Python, FastAPI, SQLAlchemy, Alembic migrations, Automated PDF/Blueprint Generators |
| **Frontend UI** | React, Vite, Tailwind CSS |
| **Infrastructure & Security** | Docker, Docker Compose (dev + prod), Nginx reverse proxy, Vercel serverless adapter, `SECURITY.md` |
| **Testing** | Automated backend test suite (`backend/tests/`) |

---

## Local Setup

```bash
# 1. Configure environment variables (never commit real secrets)
cp .env.example .env

# 2. Launch with Docker Compose
docker compose up --build
```

---

*Built by **Diego Lecourtois Palencia** — RevOps, AI Production Systems & E-Commerce Growth.*
