"""
Pydantic schemas for Activity.
"""
from pydantic import BaseModel
from typing import Optional

class ActivityBase(BaseModel):
    name: str
    description: Optional[str] = None
    video_url: Optional[str] = None
    safety_instructions: Optional[str] = None

class ActivityCreate(ActivityBase):
    pass

class Activity(ActivityBase):
    id: int

    class Config:
        orm_mode = True
