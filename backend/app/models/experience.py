"""Experience model."""

import uuid
from datetime import date
from typing import Optional

from sqlalchemy import String, Date, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class Experience(BaseModel):
    """
    Experience entity.
    
    Represents work experience.
    """
    
    __tablename__ = "experiences"
    __table_args__ = (
        {"indexes": [{"column_name": "candidate_profile_id"}]},
    )
    
    candidate_profile_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("candidate_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    company: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    role: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    
    end_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    
    description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    
    # Relationships
    candidate_profile: Mapped["CandidateProfile"] = relationship(
        "CandidateProfile",
        back_populates="experiences",
        foreign_keys=[candidate_profile_id],
    )
