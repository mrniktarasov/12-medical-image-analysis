from fastapi import APIRouter

from app.api import auth, forward, health, history, info

api_router = APIRouter()
api_router.include_router(info.router)
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(forward.router)
api_router.include_router(history.router)
