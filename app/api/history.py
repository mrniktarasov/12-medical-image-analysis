"""Роуты истории предсказаний."""
from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status

from app.core.deps import CurrentUser, SessionDep
from app.schemas.common import ErrorResponse
from app.schemas.prediction import DeleteResult, HistoryPage, OCTClass
from app.db.predictions import delete_all_predictions, delete_prediction, get_predictions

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

    # из базы данных получает отфильтрованную историю предсказаний и возвращаем с пагинацией
    items = await get_predictions(
        db=db,
        user_id=user.id,
        class_name=class_name.value if class_name else None,
        from_date=from_date,
        to_date=to_date,
        limit=limit,
        offset=offset
    )
    return HistoryPage(items=items, limit=limit, offset=offset)
    


@router.delete("", response_model=DeleteResult)
async def delete_history(user: CurrentUser, db: SessionDep) -> DeleteResult:
    """Удаляет всю историю текущего пользователя."""
    
    deleted = await delete_all_predictions(db=db, user_id=user.id)
    return DeleteResult(deleted=deleted)



@router.delete(
    "/{item_id}",
    response_model=DeleteResult,
    responses={404: {"model": ErrorResponse, "description": "Запись не найдена"}},
)
async def delete_history_item(item_id: int, user: CurrentUser, db: SessionDep) -> DeleteResult:
    """Удаляет одну запись из истории текущего пользователя."""
   
    deleted = await delete_prediction(db=db, user_id=user.id, prediction_id=item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return DeleteResult(deleted=1)
    
    