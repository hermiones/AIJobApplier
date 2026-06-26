"""Skill model."""

import uuid

from sqlalchemy import String, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class ProficiencyLevel:
    """Skill proficiency levels."""
    BEGINNER = "BEGINNER"
    INTERMEDIATE = "INTERMEDIATE"
    ADVANCED = "ADVANCED"
    EXPERT = "EXPERT"


class Skill(BaseModel):
    """
    Skill entity.
    
    Represents a skill with proficiency level.
    """
    
    __tablename__ = "skills"
    __table_args__ = (
        {"indexes": [{"column_name": "candidate_profile_id"}]},
    )
    
    candidate_profile_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("candidate_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    proficiency: Mapped[str] = mapped_column(
        String(20),
        default=ProficiencyLevel.INTERMEDIATE,
        nullable=False,
    )
    
    # Relationships
    candidate_profile: Mapped["CandidateProfile"] = relationship(
        "CandidateProfile",
        back_populates="skills",
        foreign_keys=[candidate_profile_id],
    )
