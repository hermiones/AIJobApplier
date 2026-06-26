"""Job model."""

import uuid
from typing import Optional
from datetime import datetime

from sqlalchemy import String, Float, DateTime, ForeignKey, Text, Enum as SQLEnum, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class JobStatus:
    """Job application status enum."""
    NEW = "NEW"
    SHORTLISTED = "SHORTLISTED"
    EMAIL_SENT = "EMAIL_SENT"
    APPLIED = "APPLIED"
    INTERVIEW = "INTERVIEW"
    REJECTED = "REJECTED"
    OFFER = "OFFER"
    SKIPPED = "SKIPPED"


class Job(BaseModel):
    """
    Job entity.
    
    Represents a job posting from external sources.
    """
    
    __tablename__ = "jobs"
    __table_args__ = (
        Index("idx_external_id_source", "external_id", "source"),
        Index("idx_status", "status"),
        Index("idx_posted_date", "posted_date"),
    )
    
    external_id: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    source: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    company: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    location: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    
    employment_type: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    
    experience_required: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    
    salary: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    
    description: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    
    url: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )
    
    recruiter_name: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    
    recruiter_email: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    
    recruiter_linkedin: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )
    
    posted_date: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    
    match_score: Mapped[Optional[Float]] = mapped_column(
        Float,
        nullable=True,
    )
    
    ai_summary: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    
    application_status: Mapped[str] = mapped_column(
        String(50),
        default=JobStatus.NEW,
        nullable=False,
    )
    
    # Relationships
    applications: Mapped[list["Application"]] = relationship(
        "Application",
        back_populates="job",
        cascade="all, delete-orphan",
    )
