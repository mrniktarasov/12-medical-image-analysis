"""Роут со сведениями о сервисе."""
from fastapi import APIRouter

from app.schemas.common import InfoResponse

router = APIRouter(tags=["info"])


@router.get("/info", response_model=InfoResponse)
def get_info() -> InfoResponse:
    """Возвращает название, версию, описание сервиса, модель и классы."""
    return InfoResponse(
        name="Medical Image Analysis API",
        version="0.1.0",
        description="Классификация снимков ОКТ сетчатки по четырём классам",
        model="ResNet-50",
        classes=["CNV", "DME", "DRUSEN", "NORMAL"],
    )