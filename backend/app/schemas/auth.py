"""Schemas for authentication and token management."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class Token(BaseModel):
    """Access token response."""
    access_token: str
    token_type: str = Field(default="bearer")
    expires_at: Optional[datetime]


class TokenPayload(BaseModel):
    """Decoded JWT payload."""
    sub: str
    exp: int
    type: Optional[str] = None


class UserLogin(BaseModel):
    """Login request payload."""
    email: EmailStr
    password: str


class UserRegister(BaseModel):
    """Registration request payload."""
    email: EmailStr
    password: str
    full_name: str
