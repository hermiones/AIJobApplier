"""Application-related schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class ApplicationBase(BaseModel):
    """Common application fields."""
    job_id: str
    status: str
    notes: Optional[str] = None


class ApplicationCreate(ApplicationBase):
    """Schema for creating an application."""
    pass


class ApplicationRead(ApplicationBase):
    """Schema for reading application records."""
    id: str
    user_id: str
    applied_at: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
