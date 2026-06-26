"""Job scraping endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.auth import get_current_user, get_db_session
from app.scraper.scraper_service import ScraperService
from app.models import User

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.post("/scrape")
async def scrape_jobs(
    keyword: str,
    location: str,
    remote_only: bool = False,
    experience_level: str | None = None,
    source: str = "linkedin",
    session: AsyncSession = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
):
    """Trigger job scraping from Apify and persist the results."""
    scraper = ScraperService(session)
    try:
        jobs = await scraper.scrape_jobs(
            keyword=keyword,
            location=location,
            remote_only=remote_only,
            experience_level=experience_level,
            source=source,
        )
        return {"scraped_jobs": len(jobs), "source": source}
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc))
