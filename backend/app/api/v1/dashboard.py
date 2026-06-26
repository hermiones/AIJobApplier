"""Dashboard endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.auth import get_current_user, get_db_session
from app.models import Job, Application, EmailLog
from app.models import User
from app.schemas.dashboard import DashboardStats

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/stats", response_model=DashboardStats)
async def stats(
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> DashboardStats:
    """Return application dashboard statistics."""
    total_jobs = await session.scalar(select(func.count()).select_from(Job))
    shortlisted_jobs = await session.scalar(select(func.count()).select_from(Job).where(Job.application_status == "SHORTLISTED"))
    applications_sent = await session.scalar(select(func.count()).select_from(Application))
    emails_sent = await session.scalar(select(func.count()).select_from(EmailLog).where(EmailLog.status == "SENT"))
    interviews = await session.scalar(select(func.count()).select_from(Application).where(Application.status == "INTERVIEW"))
    offers = await session.scalar(select(func.count()).select_from(Application).where(Application.status == "OFFER"))
    rejection_count = await session.scalar(select(func.count()).select_from(Application).where(Application.status == "REJECTED"))

    return DashboardStats(
        total_jobs_scraped=total_jobs or 0,
        shortlisted_jobs=shortlisted_jobs or 0,
        applications_sent=applications_sent or 0,
        emails_sent=emails_sent or 0,
        interviews=interviews or 0,
        offers=offers or 0,
        rejection_count=rejection_count or 0,
    )
