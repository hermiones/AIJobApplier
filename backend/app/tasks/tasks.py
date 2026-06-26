"""Background Celery tasks for AIJOBAPPLIER."""

from datetime import datetime

from app.tasks.celery_app import celery_app
from app.db.database import async_session_maker
from app.scraper.scraper_service import ScraperService
from app.services.ai_service import AIService
from app.services.auth_service import AuthService
from app.repositories.job_repository import JobRepository
from app.workflows.job_processing import JobProcessingWorkflow


@celery_app.task(name="aijobapplier.scrape_jobs")
async def scrape_jobs_task(keyword: str, location: str, remote_only: bool = False, experience_level: str | None = None, source: str = "linkedin"):
    """Task to scrape jobs from Apify."""
    async with async_session_maker() as session:
        scraper = ScraperService(session)
        return await scraper.scrape_jobs(
            keyword=keyword,
            location=location,
            remote_only=remote_only,
            experience_level=experience_level,
            source=source,
        )


@celery_app.task(name="aijobapplier.process_job")
async def process_job_task(job_id: str, user_id: str):
    """Task to run job processing workflow."""
    async with async_session_maker() as session:
        workflow = JobProcessingWorkflow(session=session, user_id=user_id)
        return await workflow.execute(job_id)


@celery_app.task(name="aijobapplier.send_recruiter_email")
async def send_recruiter_email_task(recipient: str, subject: str, body: str, user_id: str):
    """Task to send email via SMTP fallback."""
    async with async_session_maker() as session:
        from app.email.smtp_client import SMTPClient
        from app.repositories.email_repository import EmailRepository
        from app.models import EmailLog

        smtp_client = SMTPClient()
        sent = await smtp_client.send_email(recipient=recipient, subject=subject, body=body)
        email_log = EmailLog(
            user_id=user_id,
            recipient=recipient,
            subject=subject,
            body=body,
            sent_at=datetime.utcnow(),
            status="SENT" if sent else "FAILED",
            reply_received=False,
        )
        email_repo = EmailRepository(session)
        await email_repo.add(email_log)
        return {"sent": sent, "recipient": recipient}


@celery_app.task(name="aijobapplier.generate_cover_letter")
async def generate_cover_letter_task(job_id: str, user_id: str):
    """Task to generate cover letter content."""
    async with async_session_maker() as session:
        workflow = JobProcessingWorkflow(session=session, user_id=user_id)
        # Only run cover letter generation without full workflow if needed
        job = await JobRepository(session).get(job_id)
        profile = await workflow.profile_repo.get_by_user_id(user_id)
        if not job or not profile:
            return {}
        ai_service = AIService(session)
        cover_letter = await ai_service.generate_cover_letter(job, profile)
        return {"cover_letter": cover_letter}
