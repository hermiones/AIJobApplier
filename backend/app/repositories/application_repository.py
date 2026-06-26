"""Repository operations for Application entities."""

from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Application
from app.repositories.base import BaseRepository


class ApplicationRepository(BaseRepository[Application]):
    """Repository for application-related database operations."""

    def __init__(self, session: AsyncSession):
        super().__init__(session, Application)

    async def get_by_user_and_job(self, user_id: str, job_id: str) -> Optional[Application]:
        statement = select(Application).where(
            Application.user_id == user_id,
            Application.job_id == job_id,
        )
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()

    async def list_by_user(self, user_id: str, offset: int = 0, limit: int = 100):
        statement = select(Application).where(Application.user_id == user_id).offset(offset).limit(limit)
        result = await self.session.execute(statement)
        return result.scalars().all()
