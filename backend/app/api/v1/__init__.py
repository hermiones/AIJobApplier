"""API version 1 router definitions."""

from fastapi import APIRouter

from app.api.v1.auth import router as auth_router
from app.api.v1.jobs import router as jobs_router
from app.api.v1.profile import router as profile_router
from app.api.v1.scraper import router as scraper_router
from app.api.v1.applications import router as applications_router
from app.api.v1.emails import router as emails_router
from app.api.v1.dashboard import router as dashboard_router

router = APIRouter()
router.include_router(auth_router)
router.include_router(jobs_router)
router.include_router(profile_router)
router.include_router(scraper_router)
router.include_router(applications_router)
router.include_router(emails_router)
router.include_router(dashboard_router)
