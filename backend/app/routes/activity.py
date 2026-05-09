from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from ..models.activity import Activity
from ..schemas.activity import ActivityRead, ActivityCreate
from ..services.activity import get_activity_service

router = APIRouter(prefix="/activities", tags=["activities"])

@router.post("/", response_model=ActivityRead, status_code=status.HTTP_201_CREATED)
async def create_activity(activity: ActivityCreate, db: AsyncSession = Depends(get_activity_service)):
    new_activity = Activity(**activity.dict())
    db.add(new_activity)
    await db.commit()
    await db.refresh(new_activity)
    return new_activity

@router.get("/", response_model=List[ActivityRead])
async def list_activities(db: AsyncSession = Depends(get_activity_service)):
    result = await db.execute(select(Activity))
    activities = result.scalars().all()
    return activities
