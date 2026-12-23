"""Роут со сведениями о сервисе."""
from typing import get_args

from fastapi import APIRouter, Request

from app.core.config import settings
from app.schemas.common import InfoResponse
from app.schemas.prediction import OCTClass

router = APIRouter(tags=["info"])


@router.get("/info", response_model=InfoResponse)
def get_info(request: Request) -> InfoResponse:
    """Возвращает название, версию, описание сервиса, модель и классы."""
    return InfoResponse(
        name=request.app.title,
        version=request.app.version,
        description=request.app.description,
        model=settings.model_name,
        classes=list(get_args(OCTClass)),
    )