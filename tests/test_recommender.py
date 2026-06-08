"""
Basic tests for the recommendation engine.
Run: pytest tests/ -v
"""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app import models
from app.database import Base
from app.services.recommender import get_sem_season, build_roadmap


# ── In-memory SQLite for tests ─────────────────────────────────────────────────
@pytest.fixture(scope="session")
def db():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    # Seed minimal data
    design = models.Interest(key="design", label="Design", emoji="✏️")
    tech   = models.Interest(key="technology", label="Technology", emoji="💻")
    session.add_all([design, tech])
    session.flush()

    prog = models.Program(
        code="TEST 001", name="Test Programme", ects=120,
        icon="🧪", faculty="Test", available=True,
        studio_ects="15,10,5",
        thesis_name="Thesis", thesis_ects=27,
        thesis_description="Test thesis",
        seminar_name="Seminar", seminar_ects=3,
        seminar_description="Test seminar",
    )
    session.add(prog)
    session.flush()

    m1 = models.Module(program_id=prog.id, slug="intro_design", name="Intro Design",
                        ects=10, season="W", level=1, tags=[design])
    m2 = models.Module(program_id=prog.id, slug="core_tech", name="Core Tech",
                        ects=10, season="S", level=2, tags=[tech])
    m3 = models.Module(program_id=prog.id, slug="ext_design", name="Ext Design",
                        ects=10, season="W", level=3, tags=[design, tech])
    session.add_all([m1, m2, m3])
    session.commit()

    yield session
    session.close()


# ── Season logic tests ─────────────────────────────────────────────────────────

def test_winter_start_seasons():
    assert get_sem_season(1, "W") == "W"
    assert get_sem_season(2, "W") == "S"
    assert get_sem_season(3, "W") == "W"
    assert get_sem_season(4, "W") == "S"


def test_summer_start_seasons():
    assert get_sem_season(1, "S") == "S"
    assert get_sem_season(2, "S") == "W"
    assert get_sem_season(3, "S") == "S"
    assert get_sem_season(4, "S") == "W"


# ── Roadmap tests ─────────────────────────────────────────────────────────────

def test_roadmap_has_four_semesters(db):
    prog = db.query(models.Program).filter_by(code="TEST 001").first()
    roadmap = build_roadmap(db, prog, "W", ["design"])
    assert len(roadmap) == 4


def test_semester_four_is_thesis(db):
    prog = db.query(models.Program).filter_by(code="TEST 001").first()
    roadmap = build_roadmap(db, prog, "W", ["design"])
    sem4 = roadmap[3]
    assert sem4.sem_num == 4
    assert sem4.label == "Master Thesis"
    slugs = [c.slug for c in sem4.courses]
    assert "thesis" in slugs
    assert "seminar" in slugs


def test_winter_start_sem1_is_winter(db):
    prog = db.query(models.Program).filter_by(code="TEST 001").first()
    roadmap = build_roadmap(db, prog, "W", ["design"])
    assert roadmap[0].season == "W"


def test_summer_start_sem1_is_summer(db):
    prog = db.query(models.Program).filter_by(code="TEST 001").first()
    roadmap = build_roadmap(db, prog, "S", ["design"])
    assert roadmap[0].season == "S"


def test_interest_matching_returns_relevant_module(db):
    prog = db.query(models.Program).filter_by(code="TEST 001").first()
    roadmap = build_roadmap(db, prog, "W", ["design"])
    sem1 = roadmap[0]
    # Design module should appear for level 1 in Winter
    module_names = [c.name for c in sem1.courses]
    assert any("Design" in n for n in module_names)
