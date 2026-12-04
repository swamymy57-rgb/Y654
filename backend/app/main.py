"""Main FastAPI application for Y654 Gaming Platform."""

from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.api.router import api_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Educational Virtual Game Simulation Platform with Y654 AI Intelligence Engine",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type", "Idempotency-Key"],
)

app.include_router(api_router, prefix=settings.API_PREFIX)


@app.get("/")
async def root():
    return {
        "success": True,
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "ai_enabled": True,
        "status": "running",
        "virtual_points_only": True,
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "backend",
        "ai": "ready",
    }


# Mount frontend static files from root level frontend directory
_fe = Path(__file__).resolve().parents[2] / "frontend"
if _fe.exists():
    app.mount("/static", StaticFiles(directory=str(_fe), html=True), name="frontend")
