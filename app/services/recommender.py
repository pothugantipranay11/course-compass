"""
Course Compass – Recommendation Engine
======================================
Builds a personalised 4-semester roadmap for a given programme,
start season (W/S), selected interests, bachelor background,
and recommendation mode.

Modes
-----
deepen  = prioritise modules close to the user's selected interests/background
explore = prioritise modules that are available but less similar, to broaden exposure
"""

from sqlalchemy.orm import Session
from app import models
from app.schemas import RecommendedCourse, SemesterRecommendation


# ── Season helpers ────────────────────────────────────────────────────────────

def get_sem_season(sem_num: int, start_season: str) -> str:
    """Return 'W' or 'S' for a given semester number and start season."""
    is_odd = sem_num % 2 == 1

    if start_season == "W":
        return "W" if is_odd else "S"

    return "S" if is_odd else "W"


def season_label(season: str) -> str:
    return "Winter" if season == "W" else "Summer"


SEM_LABELS = {
    1: "Introductory",
    2: "Core",
    3: "Extension",
    4: "Master Thesis",
}


# ── Scoring and explanation helpers ───────────────────────────────────────────

def normalise_key(text: str) -> str:
    """Normalise free-text topics to compare them with stored interest keys."""
    return text.strip().lower().replace(" ", "_").replace("-", "_")


def get_module_tag_keys(module: models.Module) -> set[str]:
    """Return normalised interest keys attached to a module."""
    return {normalise_key(t.key) for t in module.tags}


def score_module(module: models.Module, interest_keys: list[str]) -> int:
    """Count how many of the module's tags match the student's profile."""
    module_tag_keys = get_module_tag_keys(module)
    profile_keys = {normalise_key(k) for k in interest_keys}
    return len(module_tag_keys & profile_keys)


def explain_module(module: models.Module, interest_keys: list[str], mode: str = "deepen") -> str:
    """Explain why a module was recommended."""
    module_tags = {normalise_key(t.key): t.label for t in module.tags}
    profile_keys = {normalise_key(k) for k in interest_keys}
    matched_keys = set(module_tags.keys()) & profile_keys

    if matched_keys:
        matched_labels = [module_tags[key] for key in matched_keys]

        if mode == "explore":
            return (
                "Recommended because it still connects to your profile through: "
                + ", ".join(matched_labels)
                + ", while broadening your roadmap with an additional perspective."
            )

        return (
            "Recommended because it matches your selected interests or bachelor background: "
            + ", ".join(matched_labels)
            + "."
        )

    if mode == "explore":
        return (
            "Recommended in explore mode because it introduces a different area while still fitting "
            "your programme structure and semester availability."
        )

    if module.is_special:
        return "Recommended as a special interdisciplinary module that broadens your study roadmap."

    return "Recommended because it fits the selected programme structure and semester availability."


def order_modules(
    modules: list[models.Module],
    interest_keys: list[str],
    mode: str,
) -> list[models.Module]:
    """
    Order modules depending on recommendation mode.

    deepen:
        Higher profile match first.

    explore:
        Lower profile match first, but special/interdisciplinary modules get slight priority.
        This creates more diverse recommendations.
    """
    if mode == "explore":
        return sorted(
            modules,
            key=lambda m: (score_module(m, interest_keys), -int(m.is_special), m.name),
        )

    return sorted(
        modules,
        key=lambda m: (score_module(m, interest_keys), -int(m.is_special), m.name),
        reverse=True,
    )


# ── Core builder ──────────────────────────────────────────────────────────────

def build_roadmap(
    db: Session,
    program: models.Program,
    start_season: str,
    interest_keys: list[str],
    mode: str = "deepen",
) -> list[SemesterRecommendation]:
    """
    Return a 4-semester roadmap as a list of SemesterRecommendation objects.
    """
    if mode not in ("deepen", "explore"):
        mode = "deepen"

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
                explanation=(
                    "Placed in the final semester because the thesis is the capstone of the programme "
                    "and should follow the introductory, core, and extension phases."
                ),
            )

            seminar_course = RecommendedCourse(
                slug="seminar",
                name=program.seminar_name,
                ects=program.seminar_ects,
                course_type="seminar",
                description=program.seminar_description,
                explanation=(
                    "Placed alongside the thesis to support final reflection, presentation, and completion."
                ),
            )

            courses = [thesis_course, seminar_course]

            semesters.append(
                SemesterRecommendation(
                    sem_num=4,
                    season=season,
                    label="Master Thesis",
                    courses=courses,
                    alternatives=[],
                    total_ects=sum(c.ects for c in courses),
                )
            )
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

        scored = order_modules(eligible, interest_keys, mode)
        scored_with_score = [(m, score_module(m, interest_keys)) for m in scored]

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
                explanation=explain_module(m, interest_keys, mode),
            )

        # Sem 3 gets 2 module picks; sem 1 and 2 get 1
        num_picks = 2 if sem_num == 3 else 1
        top = [to_recommended(m, s) for m, s in scored_with_score[:num_picks]]
        alts = [to_recommended(m, s) for m, s in scored_with_score[num_picks:num_picks + 4]]

        # Design Studio if applicable
        studio_ects = studio_ects_list[sem_num - 1]
        courses: list[RecommendedCourse] = []

        if studio_ects > 0:
            courses.append(
                RecommendedCourse(
                    slug=f"studio_sem{sem_num}",
                    name="Design Studio",
                    ects=studio_ects,
                    course_type="studio",
                    description=(
                        f"Architectural design studio project — "
                        f"available in {season_label(season)} semester."
                    ),
                    explanation=(
                        "Included because this studio is part of the programme structure and anchors "
                        "the practical project work for this semester."
                    ),
                )
            )

        courses.extend(top)

        semesters.append(
            SemesterRecommendation(
                sem_num=sem_num,
                season=season,
                label=SEM_LABELS[sem_num],
                courses=courses,
                alternatives=alts,
                total_ects=sum(c.ects for c in courses),
            )
        )

    return semesters