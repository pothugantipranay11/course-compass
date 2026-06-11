"""
Course Compass – Recommendation Engine
======================================
Builds a personalised 4-semester roadmap for a given programme,
start season (W/S), and list of student interest keys.

Semester structure
------------------
  Sem 1  Introductory  – level 1 modules  (same season as start)
  Sem 2  Core          – level 2 modules  (opposite season)
  Sem 3  Extension     – level 3 modules  (same season as start)
  Sem 4  Master Thesis – fixed            (opposite season)
"""

from sqlalchemy.orm import Session
from app import models
from app.schemas import RecommendedCourse, SemesterRecommendation


# ── Season helpers ────────────────────────────────────────────────────────────

def get_sem_season(sem_num: int, start_season: str) -> str:
    """Return 'W' or 'S' for a given semester number and start season."""
    is_odd = (sem_num % 2 == 1)
    if start_season == "W":
        return "W" if is_odd else "S"
    else:
        return "S" if is_odd else "W"


def season_label(season: str) -> str:
    return "Winter" if season == "W" else "Summer"


SEM_LABELS = {1: "Introductory", 2: "Core", 3: "Extension", 4: "Master Thesis"}


# ── Scoring ───────────────────────────────────────────────────────────────────

def score_module(module: models.Module, interest_keys: list[str]) -> int:
    """Count how many of the module's tags match the student's interests."""
    module_tag_keys = {t.key for t in module.tags}
    return len(module_tag_keys & set(interest_keys))


# ── Core builder ──────────────────────────────────────────────────────────────

def build_roadmap(
    db: Session,
    program: models.Program,
    start_season: str,
    interest_keys: list[str],
) -> list[SemesterRecommendation]:
    """
    Return a 4-semester roadmap as a list of SemesterRecommendation objects.
    """
    studio_ects_list = [int(x) for x in program.studio_ects.split(",")]
    semesters: list[SemesterRecommendation] = []

    for sem_num in range(1, 5):
        season = get_sem_season(sem_num, start_season)

        # ── Semester 4: Thesis ─────────────────────────────────────────────
        if sem_num == 4:
            thesis_course = RecommendedCourse(
                slug="thesis",
                name=program.thesis_name,
                ects=program.thesis_ects,
                course_type="thesis",
                description=program.thesis_description,
            )
            seminar_course = RecommendedCourse(
                slug="seminar",
                name=program.seminar_name,
                ects=program.seminar_ects,
                course_type="seminar",
                description=program.seminar_description,
            )
            courses = [thesis_course, seminar_course]
            semesters.append(SemesterRecommendation(
                sem_num=4,
                season=season,
                label="Master Thesis",
                courses=courses,
                alternatives=[],
                total_ects=sum(c.ects for c in courses),
            ))
            continue

        # ── Semesters 1–3: fetch eligible modules ──────────────────────────
        all_modules: list[models.Module] = (
            db.query(models.Module)
            .filter(
                models.Module.program_id == program.id,
                models.Module.level == sem_num,
            )
            .all()
        )

        # Filter by season availability
        eligible = [
            m for m in all_modules
            if m.season == "WS" or m.season == season
        ]

        # Score and sort: higher interest match first; specials slightly lower
        scored = sorted(
            eligible,
            key=lambda m: (score_module(m, interest_keys), -int(m.is_special)),
            reverse=True,
        )

        # Attach numeric score for schema
        def to_recommended(m: models.Module, s: int) -> RecommendedCourse:
            return RecommendedCourse(
                id=m.id,
                slug=m.slug,
                name=m.name,
                ects=m.ects,
                course_type="module",
                description=m.description,
                is_special=m.is_special,
                score=s,
            )

        scored_with_score = [(m, score_module(m, interest_keys)) for m in scored]

        # Design Studio (if applicable) — allocate its ECTS first
        studio_ects = studio_ects_list[sem_num - 1]
        courses: list[RecommendedCourse] = []
        if studio_ects > 0:
            courses.append(RecommendedCourse(
                slug=f"studio_sem{sem_num}",
                name="Design Studio",
                ects=studio_ects,
                course_type="studio",
                description=(
                    f"Architectural design studio project — "
                    f"available in {season_label(season)} semester."
                ),
            ))

        # Fill the semester up to 30 ECTS with the best-matching modules
        SEM_TARGET_ECTS = 30
        remaining = SEM_TARGET_ECTS - studio_ects
        picked: list[tuple] = []
        for m, s in scored_with_score:
            if remaining <= 0:
                break
            picked.append((m, s))
            remaining -= m.ects

        top = [to_recommended(m, s) for m, s in picked]
        picked_ids = {m.id for m, s in picked}
        alts = [
            to_recommended(m, s)
            for m, s in scored_with_score
            if m.id not in picked_ids
        ][:4]

        courses.extend(top)

        semesters.append(SemesterRecommendation(
            sem_num=sem_num,
            season=season,
            label=SEM_LABELS[sem_num],
            courses=courses,
            alternatives=alts,
            total_ects=sum(c.ects for c in courses),
        ))

    return semesters
