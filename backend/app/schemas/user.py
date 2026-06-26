"""User-related schemas."""

from typing import Optional

from pydantic import BaseModel, EmailStr, HttpUrl, Field


class UserBase(BaseModel):
    """Common user fields."""
    email: EmailStr
    full_name: str
    is_active: bool
    is_superuser: bool


class UserCreate(UserBase):
    """Schema for creating a new user."""
    password: str


class UserRead(UserBase):
    """Schema for returning user data."""
    id: str

    class Config:
        orm_mode = True


class CandidateProfileBase(BaseModel):
    """Common candidate profile fields."""
    phone: Optional[str] = None
    linkedin_url: Optional[HttpUrl] = None
    github_url: Optional[HttpUrl] = None
    portfolio_url: Optional[HttpUrl] = None
    current_company: Optional[str] = None
    total_experience: Optional[int] = None
    current_ctc: Optional[float] = None
    expected_ctc: Optional[float] = None
    preferred_locations: Optional[list[str]] = None
    notice_period: Optional[int] = None
    summary: Optional[str] = None


class CandidateProfileRead(CandidateProfileBase):
    """Schema for reading candidate profile data."""
    user_id: str

    class Config:
        orm_mode = True
