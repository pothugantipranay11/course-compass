from pydantic import BaseModel
from typing import Optional


class InterestBase(BaseModel):
    key: str
    label: str
    emoji: str = ""
    description: str = ""


class InterestOut(InterestBase):
    id: int

    class Config:
        from_attributes = True


class ModuleOut(BaseModel):
    id: int
    slug: str
    name: str
    ects: int
    season: str
    level: int
    description: str
    is_special: bool
    tags: list[InterestOut] = []

    class Config:
        from_attributes = True


class ProgramOut(BaseModel):
    id: int
    code: str
    name: str
    description: str
    ects: int
    icon: str
    faculty: str
    available: bool

    class Config:
        from_attributes = True


class ProgramDetail(ProgramOut):
    modules: list[ModuleOut] = []
    studio_ects: str
    thesis_name: str
    thesis_ects: int
    thesis_description: str
    seminar_name: str
    seminar_ects: int
    seminar_description: str


class RecommendRequest(BaseModel):
    program_id: int
    start_season: str
    interest_keys: list[str]
    bachelor_background: str = ""
    mode: str = "deepen"


class RecommendedCourse(BaseModel):
    id: Optional[int] = None
    slug: str
    name: str
    ects: int
    course_type: str
    description: str
    is_special: bool = False
    score: int = 0
    explanation: str = ""


class SemesterRecommendation(BaseModel):
    sem_num: int
    season: str
    label: str
    courses: list[RecommendedCourse]
    alternatives: list[RecommendedCourse] = []
    total_ects: int


class RoadmapResponse(BaseModel):
    program: ProgramOut
    start_season: str
    interests: list[str]
    semesters: list[SemesterRecommendation]
    grand_total_ects: int