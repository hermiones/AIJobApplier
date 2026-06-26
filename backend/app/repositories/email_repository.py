"""Repository operations for EmailLog entities."""

from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import EmailLog
from app.repositories.base import BaseRepository


class EmailRepository(BaseRepository[EmailLog]):
    """Repository for email log operations."""

    def __init__(self, session: AsyncSession):
        super().__init__(session, EmailLog)

    async def list_by_user(self, user_id: str, offset: int = 0, limit: int = 100):
        statement = select(EmailLog).where(EmailLog.user_id == user_id).offset(offset).limit(limit)
        result = await self.session.execute(statement)
        return result.scalars().all()

    async def get_by_recipient(self, recipient: str) -> Optional[EmailLog]:
        statement = select(EmailLog).where(EmailLog.recipient == recipient)
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()
