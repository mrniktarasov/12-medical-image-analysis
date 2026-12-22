"""Роут проверки готовности сервиса."""
from fastapi import APIRouter

from app.schemas.common import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def get_health() -> HealthResponse:
    """Возвращает ok, если сервис запущен."""
    return HealthResponse(status="ok")