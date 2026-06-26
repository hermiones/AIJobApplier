"""Email-related schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, HttpUrl


class EmailCreate(BaseModel):
    """Schema for email sending requests."""
    recipient: EmailStr
    subject: str
    body: str
    job_id: Optional[str] = None
    recruiter_id: Optional[str] = None


class EmailLogRead(BaseModel):
    """Schema for reading email logs."""
    id: str
    user_id: str
    recipient: EmailStr
    subject: str
    body: str
    sent_at: datetime
    status: str
    reply_received: Optional[bool]

    class Config:
        orm_mode = True
