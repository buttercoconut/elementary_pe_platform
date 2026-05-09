from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: int

    class Config:
        orm_mode = True

class ActivityBase(BaseModel):
    name: str
    description: str | None = None

class ActivityCreate(ActivityBase):
    pass

class ActivityRead(ActivityBase):
    id: int
    user_id: int

    class Config:
        orm_mode = True

class ScoreBase(BaseModel):
    value: float
    timestamp: datetime

class ScoreCreate(ScoreBase):
    activity_id: int
    user_id: int

class ScoreRead(ScoreBase):
    id: int
    activity_id: int
    user_id: int

    class Config:
        orm_mode = True
