"""
Course Compass – FastAPI Application
TU Wien Master Programme Recommender System
"""

from fastapi import FastAPI, Request, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from app.database import engine, get_db
from app import models
from app.routers import programs, recommender
from app.data.seed import seed

# ── Create DB tables & seed on startup ───────────────────────────────────────
models.Base.metadata.create_all(bind=engine)
seed()

# ── App instance ─────────────────────────────────────────────────────────────
app = FastAPI(
    title="Course Compass – TU Wien",
    description="Personalised master programme recommender with 4-semester roadmap",
    version="1.0.0",
)

# ── Static files & templates ──────────────────────────────────────────────────
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# ── Include API routers ───────────────────────────────────────────────────────
app.include_router(programs.router)
app.include_router(recommender.router)


# ── Page routes ───────────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/programs", response_class=HTMLResponse)
def programs_page(request: Request, db: Session = Depends(get_db)):
    all_programs = db.query(models.Program).all()
    return templates.TemplateResponse(
        "programs.html",
        {"request": request, "programs": all_programs}
    )


@app.get("/preferences/{program_id}", response_class=HTMLResponse)
def preferences_page(request: Request, program_id: int, db: Session = Depends(get_db)):
    program = db.query(models.Program).filter(models.Program.id == program_id).first()
    interests = db.query(models.Interest).all()
    return templates.TemplateResponse(
        "preferences.html",
        {"request": request, "program": program, "interests": interests}
    )


@app.get("/roadmap", response_class=HTMLResponse)
def roadmap_page(request: Request):
    return templates.TemplateResponse("roadmap.html", {"request": request})


# ── Health check ──────────────────────────────────────────────────────────────
@app.get("/health")
def health():
    return {"status": "ok", "app": "Course Compass", "version": "1.0.0"}
