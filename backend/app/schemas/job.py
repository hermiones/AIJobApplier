"""Job-related schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, HttpUrl, Field


class JobBase(BaseModel):
    """Common job fields."""
    external_id: str
    source: str
    title: str
    company: str
    location: Optional[str] = None
    employment_type: Optional[str] = None
    experience_required: Optional[str] = None
    salary: Optional[str] = None
    description: str
    url: HttpUrl
    recruiter_name: Optional[str] = None
    recruiter_email: Optional[str] = None
    recruiter_linkedin: Optional[HttpUrl] = None
    posted_date: Optional[datetime] = None


class JobCreate(JobBase):
    """Schema for creating job records."""
    pass


class JobUpdate(BaseModel):
    """Schema for patching job information."""
    application_status: Optional[str] = None
    match_score: Optional[float] = None
    ai_summary: Optional[str] = None


class JobRead(JobBase):
    """Schema for reading job records."""
    id: str
    match_score: Optional[float] = None
    ai_summary: Optional[str] = None
    application_status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
