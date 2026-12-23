"""Роут предсказания по снимку."""
from typing import Annotated

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.core.deps import CurrentUser, SessionDep
from app.schemas.common import ErrorResponse
from app.schemas.prediction import PredictionRead

router = APIRouter(tags=["forward"])

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}


@router.post(
    "/forward",
    response_model=PredictionRead,
    responses={
        400: {"model": ErrorResponse, "description": "Файл не является снимком JPEG, PNG или WebP"},
        401: {"model": ErrorResponse, "description": "Нет токена или он неверный"},
        403: {"model": ErrorResponse, "description": "Пользователь отключён"},
    },
)
async def forward(
    image: Annotated[UploadFile, File(description="Снимок ОКТ в формате JPEG, PNG или WebP")],
    user: CurrentUser,
    db: SessionDep,
) -> PredictionRead:
    """Определяет класс снимка и сохраняет результат в историю пользователя."""
    if image.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Нужен снимок в формате JPEG, PNG или WebP")

    # TODO (Василий): запустить модель и сохранить результат через create_prediction
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Модель ещё не подключена")