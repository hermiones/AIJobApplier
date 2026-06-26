"""Apify integration service for job scraping."""

import asyncio
from datetime import datetime
from typing import Any, Iterable

from apify_client import ApifyClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models import Job
from app.repositories.job_repository import JobRepository
from app.exceptions import ApifyException


class ScraperService:
    """Service that scrapes job postings using Apify."""

    def __init__(self, session: AsyncSession):
        self.session = session
        self.job_repo = JobRepository(session)
        self.client = ApifyClient(settings.apify_api_token) if settings.apify_api_token else None

    async def scrape_jobs(
        self,
        keyword: str,
        location: str,
        remote_only: bool = False,
        experience_level: str | None = None,
        source: str = "linkedin",
    ) -> list[Job]:
        """Scrape jobs from Apify and persist normalized results."""
        normalized_jobs = []
        raw_results = await self._trigger_actor(
            keyword=keyword,
            location=location,
            remote_only=remote_only,
            experience_level=experience_level,
            source=source,
        )
        for raw_job in raw_results:
            job_data = self.normalize_job(raw_job, source)
            job = await self.save_job(job_data)
            normalized_jobs.append(job)
        return normalized_jobs

    async def _trigger_actor(
        self,
        keyword: str,
        location: str,
        remote_only: bool,
        experience_level: str | None,
        source: str,
    ) -> list[dict[str, Any]]:
        """Call Apify actor and return raw job results."""
        if not self.client:
            raise ApifyException("Apify API token is not configured")

        actor_id = self._resolve_actor_id(source)
        input_payload = {
            "searchKeywords": keyword,
            "locations": [location],
            "remoteOnly": remote_only,
            "experienceLevel": experience_level,
            "maxResults": 50,
        }
        try:
            run = await asyncio.to_thread(
                lambda: self.client.actor(actor_id).call(run_input=input_payload, timeout=settings.apify_timeout)
            )
            dataset = self.client.dataset(run["defaultDatasetId"])
            items = await asyncio.to_thread(lambda: dataset.list_items().items)
            return items
        except Exception as exc:
            raise ApifyException(f"Apify job scraping failed: {exc}") from exc

    def _resolve_actor_id(self, source: str) -> str:
        """Resolve actor identifier based on a supported source."""
        source_map = {
            "linkedin": settings.apify_linkedin_actor_id,
            "indeed": settings.apify_indeed_actor_id,
            "naukri": settings.apify_linkedin_actor_id,
            "wellfound": settings.apify_linkedin_actor_id,
        }
        return source_map.get(source.lower(), settings.apify_linkedin_actor_id)

    def normalize_job(self, raw_job: dict[str, Any], source: str) -> dict[str, Any]:
        """Normalize raw Apify job payload into schema fields."""
        return {
            "external_id": raw_job.get("id") or raw_job.get("jobId") or raw_job.get("externalId"),
            "source": source.upper(),
            "title": raw_job.get("title") or raw_job.get("position") or "Unknown Title",
            "company": raw_job.get("company") or raw_job.get("employer") or "Unknown Company",
            "location": raw_job.get("location") or raw_job.get("locations") or "",
            "employment_type": raw_job.get("employmentType") or raw_job.get("jobType"),
            "experience_required": raw_job.get("experienceLevel") or raw_job.get("experience") or "",
            "salary": raw_job.get("salary") or raw_job.get("compensation") or "",
            "description": raw_job.get("description") or raw_job.get("summary") or "",
            "url": raw_job.get("url") or raw_job.get("jobUrl") or raw_job.get("link") or "",
            "recruiter_name": raw_job.get("recruiterName") or raw_job.get("contactName") or "",
            "recruiter_email": raw_job.get("recruiterEmail") or raw_job.get("contactEmail") or "",
            "recruiter_linkedin": raw_job.get("recruiterLinkedIn") or raw_job.get("recruiterLinkedin") or "",
            "posted_date": self._parse_date(raw_job.get("postedAt") or raw_job.get("postedDate") or raw_job.get("datePosted")),
            "status": "NEW",
        }

    def _parse_date(self, value: Any) -> datetime | None:
        """Parse a date or datetime value into UTC datetime."""
        if not value:
            return None
        if isinstance(value, datetime):
            return value
        try:
            return datetime.fromisoformat(str(value))
        except ValueError:
            return None

    async def save_job(self, job_data: dict[str, Any]) -> Job:
        """Save a normalized job and avoid duplicates."""
        external_id = job_data.get("external_id")
        source = job_data.get("source")
        if not external_id or not source:
            raise ApifyException("Job record is missing external_id or source")

        existing_job = await self.job_repo.get_by_external_id_and_source(external_id, source)
        if existing_job:
            for key, value in job_data.items():
                if hasattr(existing_job, key) and value is not None:
                    setattr(existing_job, key, value)
            return await self.job_repo.save(existing_job)

        job = Job(**job_data)
        return await self.job_repo.add(job)
