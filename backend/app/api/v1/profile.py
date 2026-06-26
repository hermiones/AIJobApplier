"""Candidate profile endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.auth import get_current_user, get_db_session
from app.repositories.user_repository import CandidateProfileRepository
from app.schemas.user import CandidateProfileBase, CandidateProfileRead
from app.models import User, CandidateProfile

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("", response_model=CandidateProfileRead)
async def get_profile(
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> CandidateProfileRead:
    """Get the candidate profile for the current user."""
    profile_repo = CandidateProfileRepository(session)
    profile = await profile_repo.get_by_user_id(str(current_user.id))
    if not profile:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Profile not found")
    return profile


@router.put("", response_model=CandidateProfileRead)
async def update_profile(
    payload: CandidateProfileBase,
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> CandidateProfileRead:
    """Create or update the candidate profile."""
    profile_repo = CandidateProfileRepository(session)
    profile = await profile_repo.get_by_user_id(str(current_user.id))
    if not profile:
        profile = CandidateProfile(user_id=current_user.id, **payload.dict())
        await profile_repo.add(profile)
        return profile

    for key, value in payload.dict(exclude_unset=True).items():
        setattr(profile, key, value)
    return await profile_repo.save(profile)
