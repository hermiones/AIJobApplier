"""Recruiter model."""

from sqlalchemy import String, Index
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import BaseModel


class Recruiter(BaseModel):
    """
    Recruiter entity.
    
    Represents a recruiter contact.
    """
    
    __tablename__ = "recruiters"
    __table_args__ = (
        Index("idx_email", "email"),
        Index("idx_linkedin_url", "linkedin_url"),
    )
    
    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    
    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
    )
    
    linkedin_url: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
        unique=True,
    )
    
    company: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
