"""AI service using LiteLLM for job analysis, scoring and content generation for AIJOBAPPLIER."""

from __future__ import annotations

from typing import Any
from dataclasses import dataclass

from litellm import LLM
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models import Job
from app.models import CandidateProfile
from app.exceptions import AIServiceException


@dataclass
class AIService:
    """Service for AI workflows in AIJOBAPPLIER."""
    session: AsyncSession

    def __post_init__(self) -> None:
        self.llm = self._initialize_llm()

    def _initialize_llm(self) -> LLM:
        """Initialize the LiteLLM client."""
        try:
            return LLM(
                provider=settings.llm_provider,
                model=settings.llm_model,
                api_key=settings.litellm_api_key,
            )
        except Exception as exc:
            raise AIServiceException(f"Unable to initialize LLM: {exc}") from exc

    async def analyze_job(self, job: Job, profile: CandidateProfile) -> dict[str, Any]:
        """Run job analysis on the candidate profile and job description."""
        prompt = self._build_analysis_prompt(job, profile)
        try:
            result = await self.llm.generate(prompt)
            return self._parse_json_response(result.text)
        except Exception as exc:
            raise AIServiceException(f"Job analysis failed: {exc}") from exc

    async def score_job(self, analysis: dict[str, Any]) -> float:
        """Extract a numeric score from analysis results."""
        score = analysis.get("match_score")
        if score is None:
            raise AIServiceException("AI analysis result missing match_score")
        return float(score)

    async def generate_cover_letter(self, job: Job, profile: CandidateProfile) -> str:
        """Generate a personalized cover letter."""
        prompt = self._build_cover_letter_prompt(job, profile)
        try:
            result = await self.llm.generate(prompt)
            return result.text.strip()
        except Exception as exc:
            raise AIServiceException(f"Cover letter generation failed: {exc}") from exc

    async def generate_recruiter_email(self, job: Job, profile: CandidateProfile) -> str:
        """Generate a recruiter outreach email."""
        prompt = self._build_email_prompt(job, profile)
        try:
            result = await self.llm.generate(prompt)
            return result.text.strip()
        except Exception as exc:
            raise AIServiceException(f"Recruiter email generation failed: {exc}") from exc

    async def generate_resume_suggestions(self, job: Job, profile: CandidateProfile) -> str:
        """Generate tailored resume suggestions."""
        prompt = self._build_resume_suggestions_prompt(job, profile)
        try:
            result = await self.llm.generate(prompt)
            return result.text.strip()
        except Exception as exc:
            raise AIServiceException(f"Resume suggestions failed: {exc}") from exc

    def _build_analysis_prompt(self, job: Job, profile: CandidateProfile) -> str:
        """Create the job analysis prompt."""
        return (
            f"Compare the candidate profile with the job description.\n"
            f"Candidate summary: {profile.summary or 'N/A'}\n"
            f"Skills: {', '.join(s.name for s in profile.skills) if getattr(profile, 'skills', None) else 'N/A'}\n"
            f"Current company: {profile.current_company or 'N/A'}\n"
            f"Job title: {job.title}\n"
            f"Company: {job.company}\n"
            f"Location: {job.location or 'N/A'}\n"
            f"Job description: {job.description}\n"
            f"Return JSON with keys: match_score (0-100), strengths, missing_skills, summary, recommendation."
        )

    def _build_cover_letter_prompt(self, job: Job, profile: CandidateProfile) -> str:
        """Build prompt for cover letter generation."""
        return (
            f"Write a concise, personalized cover letter for a candidate applying to {job.title} at {job.company}. "
            f"Mention current experience at {profile.current_company or 'their current company'}, "
            f"relevant skills, and why they are a strong fit. Keep it professional and under 350 words."
        )

    def _build_email_prompt(self, job: Job, profile: CandidateProfile) -> str:
        """Build prompt for recruiter email generation."""
        recruiter_name = job.recruiter_name or "Hiring Manager"
        return (
            f"Write a professional outreach email to {recruiter_name} for the {job.title} role at {job.company}. "
            f"Mention the candidate's current company ({profile.current_company or 'their current company'}), relevant experience, and a clear CTA. "
            f"Keep it under 150 words."
        )

    def _build_resume_suggestions_prompt(self, job: Job, profile: CandidateProfile) -> str:
        """Build prompt for resume suggestion generation."""
        return (
            f"Suggest specific resume improvements for a candidate applying to {job.title} at {job.company}. "
            f"Focus on relevant skills, experience highlights, and keywords from the job description."
        )

    def _parse_json_response(self, text: str) -> dict[str, Any]:
        """Parse a JSON string response from the LLM."""
        import json

        try:
            return json.loads(text)
        except json.JSONDecodeError as exc:
            raise AIServiceException(f"Failed to parse AI JSON response: {exc}") from exc
