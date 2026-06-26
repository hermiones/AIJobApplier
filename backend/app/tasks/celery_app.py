"""Celery application factory and task configuration."""

from celery import Celery

from app.core.config import settings


def make_celery() -> Celery:
    """Create and configure the Celery application."""
    celery = Celery(
        "aijobapplier",
        broker=settings.celery_broker_url,
        backend=settings.celery_result_backend,
    )
    celery.conf.update(
        task_serializer=settings.celery_task_serializer,
        accept_content=settings.celery_accept_content,
        result_serializer=settings.celery_result_serializer,
        timezone=settings.celery_timezone,
        enable_utc=True,
    )
    
    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            return self.run(*args, **kwargs)

    celery.Task = ContextTask
    return celery


celery_app = make_celery()
