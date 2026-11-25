from __future__ import annotations

from fastapi import FastAPI, Depends, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from contextlib import asynccontextmanager
from apscheduler.schedulers.background import BackgroundScheduler

from app.security_middleware import SecurityHeadersMiddleware, api_rate_limiter
from app.routers import search, analyze, compare, reports, auth, radar
from app.routers.auth import get_current_user
from app.services.opportunity_scanner import scanner_service
from app.database import Base, engine
import app.models  # noqa: F401

scheduler = BackgroundScheduler()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Ensure all tables exist on startup
    try:
        Base.metadata.create_all(bind=engine)
    except Exception:
        pass

    # Start 24/7 background scanner (every 4 hours)
    try:
        scheduler.add_job(
            scanner_service.run_scan,
            "interval",
            hours=4,
            id="radar_market_scan",
            replace_existing=True,
        )
        scheduler.start()
    except Exception as exc:
        pass
    yield
    try:
        scheduler.shutdown(wait=False)
    except Exception:
        pass


app = FastAPI(
    title="Ecommerce Research API - Flamante Lab",
    version="1.0.0",
    description="Motor algorítmico de investigación de productos y detección de vacíos de mercado",
    lifespan=lifespan,
)

# 0. Handle /api prefix from Vercel rewrites or reverse proxies
@app.middleware("http")
async def handle_api_prefix_middleware(request: Request, call_next):
    path = request.scope.get("path", "")
    if path.startswith("/api/"):
        request.scope["path"] = path[4:]
    elif path == "/api":
        request.scope["path"] = "/"
    return await call_next(request)

# 1. OWASP Top 10 Security Headers Middleware
app.add_middleware(SecurityHeadersMiddleware)

# 2. Strict CORS policy with Vercel deployment support
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8080",
        "http://127.0.0.1:8080",
    ],
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# 3. Rate Limiting Middleware
@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    client_ip = request.client.host if request.client else "unknown"
    # Rate limit search, analyze, and compare endpoints to protect quotas and ML APIs
    if any(request.url.path.startswith(p) for p in ["/search", "/analyze", "/compare"]):
        allowed, retry_after = api_rate_limiter.check(client_ip)
        if not allowed:
            return JSONResponse(
                status_code=429,
                content={"detail": f"Límite de peticiones excedido. Reintenta en {retry_after} segundos."},
                headers={"Retry-After": str(retry_after)},
            )
    return await call_next(request)


# 4. Public and Protected Routers
app.include_router(auth.router)
app.include_router(search.router, dependencies=[Depends(get_current_user)])
app.include_router(analyze.router, dependencies=[Depends(get_current_user)])
app.include_router(compare.router, dependencies=[Depends(get_current_user)])
app.include_router(reports.router, dependencies=[Depends(get_current_user)])
app.include_router(radar.router, dependencies=[Depends(get_current_user)])


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "ecommerce-research-api", "version": "1.0.0"}
