"""Service layer for activity logic."""

from typing import List
from .models.activity import Activity
from .schemas.activity import ActivityCreate, Activity as ActivitySchema
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

# Core logic: calculate score for an activity based on completion time and accuracy
# For simplicity, assume score = max(0, 100 - time_taken_in_seconds)
# In real scenario, more complex logic would be applied.

def calculate_score(time_taken: float, accuracy: float) -> int:
    """Calculate score for a single activity.

    Args:
        time_taken: Time taken in seconds.
        accuracy: Accuracy percentage (0-100).

    Returns:
        int: Calculated score.
    """
    base = max(0, 100 - int(time_taken))
    return int(base * (accuracy / 100))

async def get_activities(db: AsyncSession) -> List[ActivitySchema]:
    result = await db.execute(select(Activity))
    activities = result.scalars().all()
    return [ActivitySchema.from_orm(a) for a in activities]

async def create_activity(db: AsyncSession, activity_in: ActivityCreate) -> ActivitySchema:
    activity = Activity(**activity_in.dict())
    db.add(activity)
    await db.commit()
    await db.refresh(activity)
    return ActivitySchema.from_orm(activity)
