"""Dashboard schemas for summary statistics."""

from pydantic import BaseModel


class DashboardStats(BaseModel):
    """Dashboard statistics payload."""
    total_jobs_scraped: int
    shortlisted_jobs: int
    applications_sent: int
    emails_sent: int
    interviews: int
    offers: int
    rejection_count: int
