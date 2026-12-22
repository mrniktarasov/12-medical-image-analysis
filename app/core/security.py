"""Хеширование паролей и работа с JWT."""
from datetime import UTC, datetime, timedelta

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings

ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Возвращает bcrypt-хеш пароля. В базе хранится только он."""
    try:
        return pwd_context.verify(password, password_hash)
    except ValueError:  # пароль длиннее 72 байт bcrypt не принимает
        return False


def verify_password(password: str, password_hash: str) -> bool:
    """Проверяет, что пароль соответствует хешу из базы."""
    return pwd_context.verify(password, password_hash)


def create_access_token(user_id: int) -> str:
    """Создаёт подписанный JWT с id пользователя и сроком действия."""
    expire = datetime.now(UTC) + timedelta(minutes=settings.access_token_expire_minutes)
    return jwt.encode({"sub": str(user_id), "exp": expire}, settings.secret_key, algorithm=ALGORITHM)


def decode_access_token(token: str) -> int | None:
    """Возвращает id пользователя или None, если токен неверный или просрочен."""
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[ALGORITHM])
        return int(payload["sub"])
    except (JWTError, KeyError, ValueError):
        return None