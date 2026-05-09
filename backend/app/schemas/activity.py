from pydantic import BaseModel, Field
from typing import Optional

class ActivityBase(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str] = None
    video_url: Optional[str] = None
    safety_instructions: Optional[str] = None

class ActivityCreate(ActivityBase):
    pass

class ActivityRead(ActivityBase):
    id: int

    class Config:
        orm_mode = True
