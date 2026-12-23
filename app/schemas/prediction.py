"""Схемы предсказаний и истории."""
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

OCTClass = Literal["CNV", "DME", "DRUSEN", "NORMAL"]


class PredictionRead(BaseModel):
    """Одно предсказание: ответ POST /forward и элемент истории."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    predicted_class: OCTClass
    confidence: float = Field(ge=0, le=1, description="Уверенность модели в предсказанном классе")
    probabilities: dict[OCTClass, float] = Field(description="Уверенность модели по каждому из четырёх классов (softmax)")
    model_version: str
    created_at: datetime


class HistoryPage(BaseModel):
    """Ответ GET /history: страница истории."""

    items: list[PredictionRead]
    limit: int
    offset: int


class DeleteResult(BaseModel):
    """Ответ DELETE /history: сколько записей удалено."""

    deleted: int