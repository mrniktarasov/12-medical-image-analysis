from sqlalchemy import select, delete
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import User, PredictionHistory

from datetime import datetime
from sqlalchemy.orm import defer


async def get_user_by_id(
    db: AsyncSession,
    user_id: int,
) -> User | None:
    return await db.get(User, user_id)


async def get_user_by_username(
    db: AsyncSession,
    username: str,
) -> User | None:
    return await db.scalar(
        select(User).where(User.username == username)
    )


async def create_user(
    db: AsyncSession,
    username: str,
    password_hash: str,
) -> User:
    user = User(
        username=username,
        password_hash=password_hash,
    )

    db.add(user)

    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise

    return user

async def create_prediction(
    db: AsyncSession,
    user_id: int,
    image: bytes,
    content_type: str,
    predicted_class: str,
    confidence: float,
    probabilities: dict[str, float],
    model_version: str,
) -> PredictionHistory:

    prediction = PredictionHistory(
        user_id=user_id,
        image=image,
        content_type=content_type,
        predicted_class=predicted_class,
        confidence=confidence,
        probabilities=probabilities,
        model_version=model_version,
    )

    db.add(prediction)
    await db.commit()

    return prediction

async def get_predictions(
    db: AsyncSession,
    user_id: int,
    class_name: str | None = None,
    from_date: datetime | None = None,
    to_date: datetime | None = None,
    limit: int = 10,
    offset: int = 0,
) -> list[PredictionHistory]:

    query = (
        select(PredictionHistory)
        .options(defer(PredictionHistory.image, raiseload=True))
        .where(PredictionHistory.user_id == user_id)
    )

    if class_name is not None:
        query = query.where(
            PredictionHistory.predicted_class == class_name
        )

    if from_date is not None:
        query = query.where(
            PredictionHistory.created_at >= from_date
        )

    if to_date is not None:
        query = query.where(
            PredictionHistory.created_at <= to_date
        )

    query = (
        query
        .order_by(
            PredictionHistory.created_at.desc(),
            PredictionHistory.id.desc(),
        )
        .limit(limit)
        .offset(offset)
    )

    result = await db.scalars(query)

    return list(result.all())

async def get_prediction(
    db: AsyncSession,
    user_id: int,
    prediction_id: int,
) -> PredictionHistory | None:

    query = select(PredictionHistory).where(
        PredictionHistory.id == prediction_id,
        PredictionHistory.user_id == user_id,
    )

    return await db.scalar(query)

async def delete_prediction(

    db: AsyncSession,
    user_id: int,
    prediction_id: int,
) -> bool:

    query = delete(PredictionHistory).where(
        PredictionHistory.id == prediction_id,
        PredictionHistory.user_id == user_id,
    )

    result = await db.execute(query)
    await db.commit()

    return result.rowcount > 0

async def delete_all_predictions(
    db: AsyncSession,
    user_id: int,
) -> int:

    query = delete(PredictionHistory).where(
        PredictionHistory.user_id == user_id
    )

    result = await db.execute(query)
    await db.commit()

    return result.rowcount