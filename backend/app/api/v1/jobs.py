"""Job endpoints."""

from typing import Optional

from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.auth import get_current_user, get_db_session
from app.repositories.job_repository import JobRepository
from app.schemas.job import JobRead, JobUpdate
from app.models import User

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("/", response_model=list[JobRead])
async def list_jobs(
    status: Optional[str] = Query(None, description="Filter by job application status"),
    source: Optional[str] = Query(None, description="Filter by job source"),
    location: Optional[str] = Query(None, description="Filter by location"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> list[JobRead]:
    """List jobs with optional filtering."""
    job_repo = JobRepository(session)
    offset = (page - 1) * page_size
    jobs = await job_repo.list_filtered(
        status=status,
        source=source,
        location=location,
        offset=offset,
        limit=page_size,
    )
    return jobs


@router.get("/{job_id}", response_model=JobRead)
async def read_job(
    job_id: str,
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> JobRead:
    """Get job details by ID."""
    job_repo = JobRepository(session)
    job = await job_repo.get(job_id)
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    return job


@router.patch("/{job_id}", response_model=JobRead)
async def update_job(
    job_id: str,
    payload: JobUpdate,
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> JobRead:
    """Update job fields for the authenticated user."""
    job_repo = JobRepository(session)
    job = await job_repo.get(job_id)
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")

    if payload.application_status is not None:
        job.application_status = payload.application_status
    if payload.match_score is not None:
        job.match_score = payload.match_score
    if payload.ai_summary is not None:
        job.ai_summary = payload.ai_summary

    updated_job = await job_repo.save(job)
    return updated_job
