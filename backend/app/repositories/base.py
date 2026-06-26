"""Base repository class for database access."""

from typing import Generic, TypeVar

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import DeclarativeMeta

ModelType = TypeVar("ModelType", bound=DeclarativeMeta)


class BaseRepository(Generic[ModelType]):
    """Generic repository for CRUD operations."""

    def __init__(self, session: AsyncSession, model: ModelType):
        self.session = session
        self.model = model

    async def get(self, id: str) -> ModelType | None:
        statement = select(self.model).where(self.model.id == id)
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()

    async def list(self, offset: int = 0, limit: int = 100):
        statement = select(self.model).offset(offset).limit(limit)
        result = await self.session.execute(statement)
        return result.scalars().all()

    async def add(self, entity: ModelType) -> ModelType:
        self.session.add(entity)
        await self.session.flush()
        return entity

    async def delete(self, entity: ModelType) -> None:
        await self.session.delete(entity)

    async def save(self, entity: ModelType) -> ModelType:
        self.session.add(entity)
        await self.session.flush()
        return entity
