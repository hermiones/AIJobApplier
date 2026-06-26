"""Repository operations for User and CandidateProfile entities."""

from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import User, CandidateProfile
from app.repositories.base import BaseRepository


class UserRepository(BaseRepository[User]):
    """Repository for user-related database operations."""

    def __init__(self, session: AsyncSession):
        super().__init__(session, User)

    async def get_by_email(self, email: str) -> Optional[User]:
        statement = select(User).where(User.email == email)
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()

    async def create_user(self, user: User) -> User:
        return await self.add(user)


class CandidateProfileRepository(BaseRepository[CandidateProfile]):
    """Repository for candidate profile operations."""

    def __init__(self, session: AsyncSession):
        super().__init__(session, CandidateProfile)

    async def get_by_user_id(self, user_id: str) -> Optional[CandidateProfile]:
        statement = select(CandidateProfile).where(CandidateProfile.user_id == user_id)
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()
