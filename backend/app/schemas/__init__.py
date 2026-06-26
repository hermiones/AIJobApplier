"""Schema package exports."""

from app.schemas.auth import Token, TokenPayload, UserLogin, UserRegister
from app.schemas.user import UserBase, UserCreate, UserRead, CandidateProfileBase, CandidateProfileRead
from app.schemas.job import JobBase, JobCreate, JobRead, JobUpdate
from app.schemas.application import ApplicationBase, ApplicationCreate, ApplicationRead
from app.schemas.email import EmailCreate, EmailLogRead
from app.schemas.dashboard import DashboardStats

__all__ = [
    "Token",
    "TokenPayload",
    "UserLogin",
    "UserRegister",
    "UserBase",
    "UserCreate",
    "UserRead",
    "CandidateProfileBase",
    "CandidateProfileRead",
    "JobBase",
    "JobCreate",
    "JobRead",
    "JobUpdate",
    "ApplicationBase",
    "ApplicationCreate",
    "ApplicationRead",
    "EmailCreate",
    "EmailLogRead",
    "DashboardStats",
]
