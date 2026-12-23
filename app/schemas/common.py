"""Общие схемы: сведения о сервисе, готовность, ошибки."""
from pydantic import BaseModel


class InfoResponse(BaseModel):
    """Ответ GET /info."""

    name: str
    version: str
    description: str
    model: str
    classes: list[str]


class HealthResponse(BaseModel):
    """Ответ GET /health."""

    status: str


class ErrorResponse(BaseModel):
    """Тело ответа при ошибках 400, 401, 403, 404."""

    detail: str