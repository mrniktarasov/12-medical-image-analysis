"""Роуты истории предсказаний."""
from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status

from app.core.deps import CurrentUser, SessionDep
from app.schemas.common import ErrorResponse
from app.schemas.prediction import DeleteResult, HistoryPage, OCTClass

router = APIRouter(
    prefix="/history",
    tags=["history"],
    responses={
        401: {"model": ErrorResponse, "description": "Нет токена или он неверный"},
        403: {"model": ErrorResponse, "description": "Пользователь отключён"},
    },
)


@router.get("", response_model=HistoryPage)
async def get_history(
    user: CurrentUser,
    db: SessionDep,
    class_name: Annotated[OCTClass | None, Query(description="Фильтр по классу")] = None,
    from_date: Annotated[datetime | None, Query(description="Начало периода")] = None,
    to_date: Annotated[datetime | None, Query(description="Конец периода")] = None,
    limit: Annotated[int, Query(ge=1, le=100, description="Сколько записей вернуть")] = 10,
    offset: Annotated[int, Query(ge=0, description="Сколько записей пропустить")] = 0,
) -> HistoryPage:
    """Возвращает историю текущего пользователя, новые записи первыми."""
    # TODO (Василий): получить записи через get_predictions
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="История ещё не подключена")


@router.delete("", response_model=DeleteResult)
async def delete_history(user: CurrentUser, db: SessionDep) -> DeleteResult:
    """Удаляет всю историю текущего пользователя."""
    # TODO (Василий): удалить записи через delete_all_predictions
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Удаление ещё не подключено")


@router.delete(
    "/{item_id}",
    response_model=DeleteResult,
    responses={404: {"model": ErrorResponse, "description": "Запись не найдена"}},
)
async def delete_history_item(item_id: int, user: CurrentUser, db: SessionDep) -> DeleteResult:
    """Удаляет одну запись из истории текущего пользователя."""
    # TODO (Василий): удалить запись через delete_prediction, если вернулось False, ответить 404
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Удаление ещё не подключено")