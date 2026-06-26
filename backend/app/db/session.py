"""
Database session utilities and context managers.

Provides:
- Scoped session management
- Transaction context managers
- Session utilities
"""

from contextlib import asynccontextmanager
from typing import AsyncGenerator, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import async_session_maker


@asynccontextmanager
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Async context manager for database sessions.
    
    Usage:
        async with get_session() as session:
            result = await session.execute(query)
            
    Yields:
        AsyncSession: Database session
    """
    async with async_session_maker() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


@asynccontextmanager
async def get_transaction(session: AsyncSession) -> AsyncGenerator[AsyncSession, None]:
    """
    Async context manager for transaction handling.
    
    Usage:
        async with get_transaction(session) as txn_session:
            # make changes
            
    Args:
        session: Existing database session
        
    Yields:
        AsyncSession: Same session for transaction
    """
    try:
        yield session
        await session.commit()
    except Exception:
        await session.rollback()
        raise


async def commit_session(session: AsyncSession) -> None:
    """Explicitly commit session changes."""
    await session.commit()


async def rollback_session(session: AsyncSession) -> None:
    """Explicitly rollback session changes."""
    await session.rollback()


async def refresh_session(session: AsyncSession, instance: object) -> None:
    """
    Refresh an instance with current database state.
    
    Args:
        session: Database session
        instance: SQLAlchemy model instance to refresh
    """
    await session.refresh(instance)
