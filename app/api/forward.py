"""Роут предсказания по снимку."""
from typing import Annotated

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.core.deps import CurrentUser, SessionDep
from app.schemas.common import ErrorResponse
from app.schemas.prediction import PredictionRead
import asyncio
from pathlib import Path

from app.db.predictions import create_prediction
from app.services.inference import load_model, predict_image

router = APIRouter(tags=["forward"])

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}

docker_weights = Path("app/weights/best_retina_resnet50_no_aug_v2.pth")
local_weights = Path("CheckPoint_3/best_retina_resnet50_no_aug_v2.pth")
check_path = str(docker_weights if docker_weights.exists() else local_weights)

model = load_model(check_path)
model_version = "resnet50_no_aug_v2"


@router.post(
    "/forward",
    response_model=PredictionRead,
    status_code=201,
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

    image_bytes = await image.read()
    if not image_bytes:
        raise HTTPException(status_code=400, detail='Файл пустой')

    result = predict_image(model, image_bytes) # импортировали с файла инференс

    # сохраняем результат предсказания в базу данных и возвращаем созданную запись
    return await create_prediction(
        db=db,
        user_id=user.id,
        image=image_bytes,
        content_type=image.content_type,
        model_version=model_version,
        **result, # predicted_class, confidence, probabilities
    )       



