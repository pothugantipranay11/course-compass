from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Table
from sqlalchemy.orm import relationship
from app.database import Base

# ── Association table: Module ↔ Interest (many-to-many) ──────────────────────
module_tags = Table(
    "module_tags",
    Base.metadata,
    Column("module_id",   Integer, ForeignKey("modules.id"),   primary_key=True),
    Column("interest_id", Integer, ForeignKey("interests.id"), primary_key=True),
)


class Program(Base):
    """A TU Wien master programme (e.g. Architecture 066 443)."""
    __tablename__ = "programs"

    id          = Column(Integer, primary_key=True, index=True)
    code        = Column(String(20), unique=True, index=True, nullable=False)
    name        = Column(String(120), nullable=False)
    description = Column(String(400))
    ects        = Column(Integer, default=120)
    icon        = Column(String(10), default="🎓")
    faculty     = Column(String(120))
    available   = Column(Boolean, default=False)

    # Studio ECTS per semester (stored as comma-separated string "15,10,5")
    studio_ects = Column(String(20), default="0,0,0")

    # Thesis / seminar info
    thesis_name        = Column(String(120), default="Master Thesis")
    thesis_ects        = Column(Integer, default=27)
    thesis_description = Column(String(300), default="")
    seminar_name       = Column(String(120), default="Seminar & Final Exam")
    seminar_ects       = Column(Integer, default=3)
    seminar_description= Column(String(300), default="")

    modules = relationship("Module", back_populates="program", cascade="all, delete-orphan")


class Module(Base):
    """A course module within a programme (10 ECTS specialisation block)."""
    __tablename__ = "modules"

    id          = Column(Integer, primary_key=True, index=True)
    program_id  = Column(Integer, ForeignKey("programs.id"), nullable=False)
    slug        = Column(String(60), nullable=False)   # short unique key within program
    name        = Column(String(200), nullable=False)
    ects        = Column(Integer, default=10)

    # 'W' = Winter only | 'S' = Summer only | 'WS' = both
    season      = Column(String(2), default="WS")

    # 1 = Introductory | 2 = Core | 3 = Extension / Advanced
    level       = Column(Integer, default=1)

    description = Column(String(400), default="")
    is_special  = Column(Boolean, default=False)   # Sondermodul

    program = relationship("Program", back_populates="modules")
    tags    = relationship("Interest", secondary=module_tags, back_populates="modules")


class Interest(Base):
    """A student interest category (e.g. 'design', 'technology')."""
    __tablename__ = "interests"

    id          = Column(Integer, primary_key=True, index=True)
    key         = Column(String(40), unique=True, nullable=False)
    label       = Column(String(80), nullable=False)
    emoji       = Column(String(10), default="")
    description = Column(String(200), default="")

    modules = relationship("Module", secondary=module_tags, back_populates="tags")
