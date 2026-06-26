"""Repository operations for Job entities."""

from datetime import datetime, timedelta
from typing import Optional

from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Job
from app.repositories.base import BaseRepository


class JobRepository(BaseRepository[Job]):
    """Repository for job-related database operations."""

    def __init__(self, session: AsyncSession):
        super().__init__(session, Job)

    async def get_by_external_id_and_source(self, external_id: str, source: str) -> Optional[Job]:
        statement = select(Job).where(
            and_(Job.external_id == external_id, Job.source == source)
        )
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()

    async def get_by_ids(self, ids: list[str]) -> list[Job]:
        statement = select(Job).where(Job.id.in_(ids))
        result = await self.session.execute(statement)
        return result.scalars().all()

    async def list_filtered(
        self,
        status: Optional[str] = None,
        source: Optional[str] = None,
        location: Optional[str] = None,
        offset: int = 0,
        limit: int = 100,
    ) -> list[Job]:
        statement = select(Job)
        if status:
            statement = statement.where(Job.application_status == status)
        if source:
            statement = statement.where(Job.source == source)
        if location:
            statement = statement.where(Job.location.ilike(f"%{location}%"))
        statement = statement.offset(offset).limit(limit)
        result = await self.session.execute(statement)
        return result.scalars().all()

    async def update_status(self, job: Job, status: str) -> Job:
        job.application_status = status
        return await self.save(job)

    async def prune_old_jobs(self, days: int) -> None:
        cutoff = datetime.utcnow() - timedelta(days=days)
        statement = select(Job).where(Job.created_at < cutoff)
        result = await self.session.execute(statement)
        for job in result.scalars().all():
            await self.delete(job)
