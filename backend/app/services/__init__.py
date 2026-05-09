from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from . import models

async def calculate_score(activity_id: int, user_id: int, session: AsyncSession) -> float:
    # Dummy logic: count activities and multiply by 10
    result = await session.execute(
        "SELECT COUNT(*) FROM activities WHERE user_id = :uid", {"uid": user_id}
    )
    count = result.scalar_one()
    return count * 10.0

async def create_score(score_data, session: AsyncSession):
    score = models.Score(**score_data.dict())
    session.add(score)
    await session.commit()
    await session.refresh(score)
    return score
