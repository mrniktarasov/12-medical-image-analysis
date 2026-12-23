"""Зависимости FastAPI: сессия базы и текущий пользователь."""
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import decode_access_token
from app.db.users import get_user_by_id
from app.db.models import User
from app.db.session import get_session

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

SessionDep = Annotated[AsyncSession, Depends(get_session)]


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: SessionDep) -> User:
    """Находит пользователя по токену. Ошибка 401, если токен неверный или просрочен."""
    invalid_token = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Неверный или просроченный токен",
        headers={"WWW-Authenticate": "Bearer"},
    )
    user_id = decode_access_token(token)

    if user_id is None:
        raise invalid_token

    user = await get_user_by_id(db, user_id)

    if user is None:
        raise invalid_token

    return user


async def get_current_active_user(user: Annotated[User, Depends(get_current_user)]) -> User:
    """Пропускает только активного пользователя. Ошибка 403, если он отключён."""
    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Пользователь отключён")

    return user


CurrentUser = Annotated[User, Depends(get_current_active_user)]