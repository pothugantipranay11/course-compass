from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models
from app.schemas import ProgramOut, ProgramDetail, InterestOut

router = APIRouter(prefix="/api/programs", tags=["programs"])


@router.get("/", response_model=list[ProgramOut])
def list_programs(db: Session = Depends(get_db)):
    return db.query(models.Program).all()


@router.get("/interests", response_model=list[InterestOut])
def list_interests(db: Session = Depends(get_db)):
    return db.query(models.Interest).all()


@router.get("/{program_id}", response_model=ProgramDetail)
def get_program(program_id: int, db: Session = Depends(get_db)):
    program = db.query(models.Program).filter(models.Program.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Programme not found")
    return program
