"""WorkflowExecution model."""

import uuid
from typing import Optional

from sqlalchemy import String, Float, ForeignKey, Text, DateTime, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from app.models.base import BaseModel


class WorkflowExecution(BaseModel):
    """
    WorkflowExecution entity.
    
    Tracks AI workflow executions for job processing.
    """
    
    __tablename__ = "workflow_executions"
    __table_args__ = (
        Index("idx_user_id", "user_id"),
        Index("idx_workflow_name", "workflow_name"),
        Index("idx_status", "status"),
    )
    
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    workflow_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    status: Mapped[str] = mapped_column(
        String(50),
        default="PENDING",
        nullable=False,
    )
    
    execution_time: Mapped[Optional[Float]] = mapped_column(
        Float,
        nullable=True,
    )
    
    error_message: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    
    started_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    
    completed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    
    # Relationships
    user: Mapped["User"] = relationship(
        "User",
        back_populates="workflow_executions",
        foreign_keys=[user_id],
    )
