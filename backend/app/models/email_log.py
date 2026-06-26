"""EmailLog model."""

import uuid
from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, ForeignKey, String, Text, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class EmailLog(BaseModel):
    """
    EmailLog entity.
    
    Tracks sent emails and responses.
    """
    
    __tablename__ = "email_logs"
    __table_args__ = (
        Index("idx_user_id", "user_id"),
        Index("idx_sent_at", "sent_at"),
        Index("idx_status", "status"),
    )
    
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    recipient: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    subject: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    body: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    
    sent_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )
    
    status: Mapped[str] = mapped_column(
        String(50),
        default="SENT",
        nullable=False,
    )
    
    reply_received: Mapped[Optional[bool]] = mapped_column(
        nullable=True,
    )
    
    # Relationships
    user: Mapped["User"] = relationship(
        "User",
        back_populates="email_logs",
        foreign_keys=[user_id],
    )
