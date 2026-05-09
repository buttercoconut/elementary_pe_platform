from fastapi import APIRouter, HTTPException, status
from typing import List
from datetime import datetime

from app.models.activity import Activity
from app.schemas.activity import ActivityCreate, ActivityUpdate

router = APIRouter()

# In‑memory store for demo purposes
activities: List[Activity] = []

@router.get("/", response_model=List[Activity])
async def list_activities():
    return activities

@router.post("/", response_model=Activity, status_code=status.HTTP_201_CREATED)
async def create_activity(activity_in: ActivityCreate):
    new_id = len(activities) + 1
    now = datetime.utcnow()
    activity = Activity(
        id=new_id,
        name=activity_in.name,
        description=activity_in.description,
        duration_minutes=activity_in.duration_minutes,
        calories_burned=activity_in.calories_burned,
        created_at=now,
        updated_at=now,
    )
    activities.append(activity)
    return activity

@router.get("/{activity_id}", response_model=Activity)
async def get_activity(activity_id: int):
    for act in activities:
        if act.id == activity_id:
            return act
    raise HTTPException(status_code=404, detail="Activity not found")

@router.put("/{activity_id}", response_model=Activity)
async def update_activity(activity_id: int, activity_in: ActivityUpdate):
    for act in activities:
        if act.id == activity_id:
            if activity_in.name is not None:
                act.name = activity_in.name
            if activity_in.description is not None:
                act.description = activity_in.description
            if activity_in.duration_minutes is not None:
                act.duration_minutes = activity_in.duration_minutes
            if activity_in.calories_burned is not None:
                act.calories_burned = activity_in.calories_burned
            act.updated_at = datetime.utcnow()
            return act
    raise HTTPException(status_code=404, detail="Activity not found")

@router.delete("/{activity_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_activity(activity_id: int):
    global activities
    activities = [act for act in activities if act.id != activity_id]
    return
