"""Роуты регистрации и входа."""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.exc import IntegrityError

from app.core.deps import SessionDep
from app.core.security import create_access_token, hash_password, verify_password
from app.db.users import create_user, get_user_by_username
from app.db.models import User
from app.schemas.auth import Token, UserCreate, UserRead
from app.schemas.common import ErrorResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post(
    "/register",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
    responses={400: {"model": ErrorResponse, "description": "Логин уже занят"}},
)
async def register(data: UserCreate, db: SessionDep) -> User:
    """Регистрирует пользователя по логину и паролю."""
    try:
        return await create_user(db, data.username, hash_password(data.password))
    except IntegrityError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Логин уже занят") from None


@router.post(
    "/login",
    response_model=Token,
    responses={
        401: {"model": ErrorResponse, "description": "Неверный логин или пароль"},
        403: {"model": ErrorResponse, "description": "Пользователь отключён"},
    },
)
async def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: SessionDep) -> Token:
    """Проверяет логин и пароль и выдаёт JWT."""
    user = await get_user_by_username(db, form.username)

    if user is None or not verify_password(form.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный логин или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Пользователь отключён")

    return Token(access_token=create_access_token(user.id))