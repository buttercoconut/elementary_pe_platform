from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models.activity import Activity
from ..schemas.activity import ActivityRead

async def get_activity_by_id(db: AsyncSession, activity_id: int) -> Activity:
    result = await db.execute(select(Activity).where(Activity.id == activity_id))
    activity = result.scalar_one_or_none()
    if not activity:
        raise ValueError("Activity not found")
    return activity

async def calculate_score(activity: Activity, duration_minutes: int) -> int:
    """Simple scoring: base points + duration bonus"""
    base_points = 10
    bonus = duration_minutes * 2
    return base_points + bonus
