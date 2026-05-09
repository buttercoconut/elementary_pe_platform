"""
Service layer for Activity business logic.
"""
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models.activity import Activity
from ..schemas.activity import ActivityCreate, Activity as ActivitySchema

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
