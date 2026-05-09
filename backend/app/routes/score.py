from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from .. import database, schemas, services, models

router = APIRouter(prefix="/scores", tags=["scores"])

@router.post("/", response_model=schemas.ScoreRead)
async def create_score(score: schemas.ScoreCreate, db: AsyncSession = Depends(database.get_session)):
    # calculate score using service
    value = await services.calculate_score(score.activity_id, score.user_id, db)
    score_data = score.copy(update={"value": value})
    db_score = await services.create_score(score_data, db)
    return schemas.ScoreRead.from_orm(db_score)

@router.get("/", response_model=list[schemas.ScoreRead])
async def read_scores(skip: int = 0, limit: int = 10, db: AsyncSession = Depends(database.get_session)):
    result = await db.execute("SELECT * FROM scores LIMIT :limit OFFSET :skip", {"limit": limit, "skip": skip})
    scores = result.fetchall()
    return [schemas.ScoreRead.from_orm(s) for s in scores]
