"""
FastAPI router for Activity endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..dependencies import get_db
from ..schemas.activity import ActivityCreate, Activity as ActivitySchema
from ..services.activity import get_activities, create_activity

router = APIRouter(prefix="/activities", tags=["activities"])

@router.get("/", response_model=list[ActivitySchema])
async def read_activities(db: AsyncSession = Depends(get_db)):
    return await get_activities(db)

@router.post("/", response_model=ActivitySchema, status_code=status.HTTP_201_CREATED)
async def add_activity(activity_in: ActivityCreate, db: AsyncSession = Depends(get_db)):
    return await create_activity(db, activity_in)
