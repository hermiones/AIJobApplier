"""LangGraph workflow for job analysis and content generation."""

from datetime import datetime
from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from langgraph import Graph, Node, Workflow

from app.services.ai_service import AIService
from app.repositories.job_repository import JobRepository
from app.repositories.user_repository import CandidateProfileRepository
from app.models import Job
from app.models.workflow_execution import WorkflowExecution


class JobProcessingWorkflow:
    """Process jobs using LangGraph workflow orchestration."""

    def __init__(self, session: AsyncSession, user_id: str):
        self.session = session
        self.user_id = user_id
        self.job_repo = JobRepository(session)
        self.profile_repo = CandidateProfileRepository(session)
        self.ai_service = AIService(session)

    async def execute(self, job_id: str) -> dict[str, Any]:
        """Run the workflow for a single job."""
        workflow_execution = WorkflowExecution(
            user_id=self.user_id,
            workflow_name="job_processing",
            status="RUNNING",
            started_at=datetime.utcnow(),
        )
        self.session.add(workflow_execution)
        await self.session.flush()

        try:
            job = await self.job_repo.get(job_id)
            if not job:
                raise ValueError("Job not found")
            profile = await self.profile_repo.get_by_user_id(self.user_id)
            if not profile:
                raise ValueError("Candidate profile not found")

            graph = Graph(name="job_processing")
            fetch_node = Node("fetch_job")
            analyze_node = Node("analyze_job")
            score_node = Node("score_job")
            decision_node = Node("decision")
            resume_node = Node("resume_suggestions")
            cover_letter_node = Node("cover_letter")
            email_node = Node("recruiter_email")
            save_node = Node("save_results")
            skip_node = Node("skip_job")

            graph.add_nodes(
                fetch_node,
                analyze_node,
                score_node,
                decision_node,
                resume_node,
                cover_letter_node,
                email_node,
                save_node,
                skip_node,
            )

            graph.add_edge(fetch_node, analyze_node)
            graph.add_edge(analyze_node, score_node)
            graph.add_edge(score_node, decision_node)
            graph.add_edge(decision_node, resume_node, condition=lambda context: context["score"] >= 75)
            graph.add_edge(decision_node, skip_node, condition=lambda context: context["score"] < 75)
            graph.add_edge(resume_node, cover_letter_node)
            graph.add_edge(cover_letter_node, email_node)
            graph.add_edge(email_node, save_node)

            context = {
                "job": job,
                "profile": profile,
                "analysis": None,
                "score": 0,
                "cover_letter": None,
                "recruiter_email": None,
                "resume_suggestions": None,
            }

            context["analysis"] = await self.ai_service.analyze_job(job, profile)
            context["score"] = await self.ai_service.score_job(context["analysis"])
            if context["score"] >= 75:
                context["resume_suggestions"] = await self.ai_service.generate_resume_suggestions(job, profile)
                context["cover_letter"] = await self.ai_service.generate_cover_letter(job, profile)
                context["recruiter_email"] = await self.ai_service.generate_recruiter_email(job, profile)
                job.match_score = context["score"]
                job.ai_summary = context["analysis"].get("summary")
                job.application_status = "SHORTLISTED"
            else:
                job.application_status = "SKIPPED"

            await self.job_repo.save(job)
            workflow_execution.status = "COMPLETED"
            workflow_execution.execution_time = (datetime.utcnow() - workflow_execution.started_at).total_seconds()
            workflow_execution.completed_at = datetime.utcnow()
            await self.session.flush()

            return {
                "job_id": str(job.id),
                "status": job.application_status,
                "score": context["score"],
                "analysis": context["analysis"],
                "resume_suggestions": context["resume_suggestions"],
                "cover_letter": context["cover_letter"],
                "recruiter_email": context["recruiter_email"],
            }
        except Exception as exc:
            workflow_execution.status = "FAILED"
            workflow_execution.error_message = str(exc)
            workflow_execution.completed_at = datetime.utcnow()
            await self.session.flush()
            raise
