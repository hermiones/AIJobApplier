"""Application model."""

import uuid
from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, ForeignKey, Text, String, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class Application(BaseModel):
    """
    Application entity.
    
    Tracks job applications submitted.
    """
    
    __tablename__ = "applications"
    __table_args__ = (
        Index("idx_user_job", "user_id", "job_id"),
        Index("idx_status", "status"),
        Index("idx_applied_at", "applied_at"),
    )
    
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    job_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("jobs.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    status: Mapped[str] = mapped_column(
        String(50),
        default="APPLIED",
        nullable=False,
    )
    
    applied_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )
    
    notes: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    
    # Relationships
    user: Mapped["User"] = relationship(
        "User",
        back_populates="applications",
        foreign_keys=[user_id],
    )
    
    job: Mapped["Job"] = relationship(
        "Job",
        back_populates="applications",
        foreign_keys=[job_id],
    )
