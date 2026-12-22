"""Схемы регистрации и входа."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class UserCreate(BaseModel):
    """Запрос POST /auth/register."""

    username: str = Field(min_length=3, max_length=100, pattern=r"^[A-Za-z0-9_.-]+$", examples=["vitaly"])
    password: str = Field(min_length=8, examples=["strong-password"])

    @field_validator("password")
    @classmethod
    def check_password_size(cls, value: str) -> str:
        """bcrypt принимает не больше 72 байт (русская буква занимает 2 байта)."""
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Пароль слишком длинный: максимум 72 байта")
        return value


class UserRead(BaseModel):
    """Данные пользователя в ответе, без хеша пароля."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    is_active: bool
    created_at: datetime


class Token(BaseModel):
    """Ответ POST /auth/login."""

    access_token: str
    token_type: str = "bearer"