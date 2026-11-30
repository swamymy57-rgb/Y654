"""Consolidated API router for Y654 Gaming Platform."""

from fastapi import APIRouter
from app.api.routes import ai

api_router = APIRouter()
api_router.include_router(ai.router)

# Safely include other available modules if present
for mod_name in ["health", "users", "auth", "wallet", "games", "game_play", "game_sessions", "game_results"]:
    try:
        mod = __import__(f"app.api.routes.{mod_name}", fromlist=["router"])
        if hasattr(mod, "router"):
            api_router.include_router(mod.router)
    except ImportError:
        pass
