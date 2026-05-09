"""
FastAPI router for activity endpoints.
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import List

from app.models.activity import Activity
from app.schemas.activity import ActivityRead
from app.services.score import calculate_score

router = APIRouter(prefix="/activities", tags=["activities"])

# In‑memory store for demo purposes
ACTIVITIES: List[Activity] = [
    Activity(
        id=1,
        name="줄넘기",
        description="높이 뛰어넘기와 리듬을 맞추는 운동",
        video_url="https://example.com/jump_rope.mp4",
        safety_rules=["발목 보호", "적절한 신발 착용"],
    ),
    Activity(
        id=2,
        name="피구",
        description="공을 던져 상대를 맞추는 팀 스포츠",
        video_url="https://example.com/keep_away.mp4",
        safety_rules=["공 부상 방지", "적절한 보호 장비"],
    ),
    Activity(
        id=3,
        name="축구",
        description="공을 차서 골을 넣는 팀 스포츠",
        video_url="https://example.com/soccer.mp4",
        safety_rules=["헤드 가드 착용", "적절한 신발 착용"],
    ),
]

@router.get("/", response_model=List[ActivityRead])
async def list_activities():
    return [ActivityRead.from_orm(a) for a in ACTIVITIES]

@router.get("/{activity_id}/score", response_model=int)
async def get_activity_score(activity_id: int, level: int = 1):
    activity = next((a for a in ACTIVITIES if a.id == activity_id), None)
    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")
    return calculate_score(activity_id, level)
