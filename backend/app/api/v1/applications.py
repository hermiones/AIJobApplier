"""Application endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

from app.dependencies.auth import get_current_user, get_db_session
from app.repositories.application_repository import ApplicationRepository
from app.repositories.job_repository import JobRepository
from app.schemas.application import ApplicationCreate, ApplicationRead
from app.models import User, Application

router = APIRouter(prefix="/applications", tags=["applications"])


@router.post("/", response_model=ApplicationRead, status_code=status.HTTP_201_CREATED)
async def create_application(
    payload: ApplicationCreate,
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> ApplicationRead:
    """Create an application record for a job."""
    job_repo = JobRepository(session)
    job = await job_repo.get(payload.job_id)
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")

    application_repo = ApplicationRepository(session)
    existing = await application_repo.get_by_user_and_job(str(current_user.id), payload.job_id)
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Application already exists")

    application = Application(
        user_id=current_user.id,
        job_id=payload.job_id,
        status=payload.status,
        applied_at=datetime.utcnow(),
        notes=payload.notes,
    )
    application = await application_repo.add(application)
    return application


@router.get("/", response_model=list[ApplicationRead])
async def list_applications(
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> list[ApplicationRead]:
    """List applications for the current user."""
    application_repo = ApplicationRepository(session)
    return await application_repo.list_by_user(str(current_user.id))
