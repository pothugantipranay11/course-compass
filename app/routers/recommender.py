from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models
from app.schemas import RecommendRequest, RoadmapResponse, ProgramOut
from app.services.recommender import build_roadmap

router = APIRouter(prefix="/api/recommend", tags=["recommender"])


@router.post("/", response_model=RoadmapResponse)
def recommend(req: RecommendRequest, db: Session = Depends(get_db)):
    program = db.query(models.Program).filter(models.Program.id == req.program_id).first()

    if not program:
        raise HTTPException(status_code=404, detail="Programme not found")

    if not program.available:
        raise HTTPException(status_code=400, detail="Programme not yet available")

    if req.start_season not in ("W", "S"):
        raise HTTPException(status_code=422, detail="start_season must be 'W' or 'S'")

    extra_interests = list(req.interest_keys)

    if req.bachelor_background:
        extra_interests.extend(
            [
                topic.strip().lower().replace(" ", "_")
                for topic in req.bachelor_background.split(",")
                if topic.strip()
            ]
        )

    semesters = build_roadmap(db, program, req.start_season, extra_interests, req.mode)
    grand_total = sum(s.total_ects for s in semesters)

    return RoadmapResponse(
        program=ProgramOut.model_validate(program),
        start_season=req.start_season,
        interests=req.interest_keys,
        semesters=semesters,
        grand_total_ects=grand_total,
    )