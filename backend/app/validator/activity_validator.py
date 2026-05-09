# Example validator for activity data
from pydantic import BaseModel, validator

class ActivityValidator(BaseModel):
    name: str
    description: str | None = None

    @validator("name")
    def name_must_not_be_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("name must not be empty")
        return v
