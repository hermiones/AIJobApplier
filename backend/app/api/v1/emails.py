"""Email endpoints."""

from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.dependencies.auth import get_current_user, get_db_session
from app.repositories.email_repository import EmailRepository
from app.schemas.email import EmailCreate, EmailLogRead
from app.models import User, EmailLog
from app.email.smtp_client import SMTPClient

router = APIRouter(prefix="/emails", tags=["emails"])


@router.post("/send", response_model=EmailLogRead, status_code=status.HTTP_201_CREATED)
async def send_email(
    payload: EmailCreate,
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> EmailLogRead:
    """Send an email to a recruiter or contact."""
    if not settings.enable_email_sending:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Email sending is disabled")

    smtp_client = SMTPClient()
    sent = await smtp_client.send_email(
        recipient=payload.recipient,
        subject=payload.subject,
        body=payload.body,
    )
    email_log = EmailLog(
        user_id=current_user.id,
        recipient=payload.recipient,
        subject=payload.subject,
        body=payload.body,
        sent_at=datetime.utcnow(),
        status="SENT" if sent else "FAILED",
        reply_received=False,
    )
    email_repo = EmailRepository(session)
    return await email_repo.add(email_log)


@router.get("/logs", response_model=list[EmailLogRead])
async def list_email_logs(
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> list[EmailLogRead]:
    """List all email logs for the current user."""
    email_repo = EmailRepository(session)
    return await email_repo.list_by_user(str(current_user.id))
