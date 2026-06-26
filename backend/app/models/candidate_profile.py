"""CandidateProfile model."""

import uuid
from typing import Optional

from sqlalchemy import String, Integer, Float, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class CandidateProfile(BaseModel):
    """
    Candidate profile entity.
    
    Contains user's professional information and preferences.
    """
    
    __tablename__ = "candidate_profiles"
    __table_args__ = (
        {"indexes": [{"column_name": "user_id", "unique": True}]},
    )
    
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
    )
    
    phone: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )
    
    linkedin_url: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )
    
    github_url: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )
    
    portfolio_url: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )
    
    current_company: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    
    total_experience: Mapped[Optional[Integer]] = mapped_column(
        Integer,
        nullable=True,
    )
    
    current_ctc: Mapped[Optional[Float]] = mapped_column(
        Float,
        nullable=True,
    )
    
    expected_ctc: Mapped[Optional[Float]] = mapped_column(
        Float,
        nullable=True,
    )
    
    preferred_locations: Mapped[Optional[list[str]]] = mapped_column(
        JSON,
        nullable=True,
    )
    
    notice_period: Mapped[Optional[Integer]] = mapped_column(
        Integer,
        nullable=True,
    )
    
    summary: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    
    # Relationships
    user: Mapped["User"] = relationship(
        "User",
        back_populates="candidate_profile",
        foreign_keys=[user_id],
    )
    
    skills: Mapped[list["Skill"]] = relationship(
        "Skill",
        back_populates="candidate_profile",
        cascade="all, delete-orphan",
    )
    
    experiences: Mapped[list["Experience"]] = relationship(
        "Experience",
        back_populates="candidate_profile",
        cascade="all, delete-orphan",
    )
    
    resumes: Mapped[list["Resume"]] = relationship(
        "Resume",
        back_populates="candidate_profile",
        cascade="all, delete-orphan",
    )
