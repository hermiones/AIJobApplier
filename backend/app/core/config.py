"""
Configuration management for AIJOBAPPLIER.

Uses Pydantic v2 Settings for environment variable management.
Supports multiple environments: development, staging, production.
"""

from functools import lru_cache
from typing import Optional

from pydantic_settings import BaseSettings
from pydantic import Field, HttpUrl


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    All sensitive values should be set via environment variables.
    """
    
    # ============== Application ==============
    app_name: str = "AIJOBAPPLIER"
    app_version: str = "1.0.0"
    environment: str = Field(default="development", pattern="^(development|staging|production)$")
    debug: bool = Field(default=False)
    
    # ============== API ==============
    api_prefix: str = "/api/v1"
    api_title: str = "AIJOBAPPLIER Job Application Agent"
    api_description: str = "Production-grade AI-powered Job Application Platform"
    
    # ============== Database ==============
    database_url: str = Field(
        default="postgresql+asyncpg://aijobapplier:aijobapplier@localhost:5432/aijobapplier",
        description="PostgreSQL connection URL with asyncpg driver"
    )
    database_echo: bool = Field(default=False, description="Log all SQL queries")
    database_pool_size: int = Field(default=20, ge=1)
    database_max_overflow: int = Field(default=10, ge=0)
    
    # ============== JWT Security ==============
    secret_key: str = Field(
        default="change-me-in-production-with-a-strong-key",
        description="Secret key for JWT signing. Must be set in production."
    )
    algorithm: str = Field(default="HS256")
    access_token_expire_minutes: int = Field(default=30)
    refresh_token_expire_days: int = Field(default=7)
    
    # ============== Redis ==============
    redis_url: str = Field(
        default="redis://localhost:6379/0",
        description="Redis connection URL for caching and queues"
    )
    redis_db: int = Field(default=0)
    
    # ============== Celery ==============
    celery_broker_url: str = Field(
        default="redis://localhost:6379/1",
        description="Celery broker URL"
    )
    celery_result_backend: str = Field(
        default="redis://localhost:6379/2",
        description="Celery result backend URL"
    )
    celery_task_serializer: str = Field(default="json")
    celery_accept_content: list[str] = Field(default=["json"])
    celery_result_serializer: str = Field(default="json")
    celery_timezone: str = Field(default="UTC")
    
    # ============== AI / LLM ==============
    llm_provider: str = Field(default="gemini", description="LLM provider: gemini, openai, claude, groq, ollama")
    llm_model: str = Field(default="gemini-2.5-flash", description="Model name")
    litellm_api_key: Optional[str] = Field(default=None, description="API key for LLM provider")
    google_api_key: Optional[str] = Field(default=None, description="Google API key for Gemini")
    openai_api_key: Optional[str] = Field(default=None, description="OpenAI API key")
    anthropic_api_key: Optional[str] = Field(default=None, description="Anthropic API key")
    groq_api_key: Optional[str] = Field(default=None, description="Groq API key")
    ollama_base_url: Optional[str] = Field(default=None, description="Ollama base URL")
    
    # ============== Apify ==============
    apify_api_token: Optional[str] = Field(default=None, description="Apify API token for job scraping")
    apify_linkedin_actor_id: str = Field(default="nwV0wVGwSKYpH2vPY", description="Apify LinkedIn jobs actor ID")
    apify_indeed_actor_id: str = Field(default="GLCLsL83cvYFvX0v5", description="Apify Indeed jobs actor ID")
    apify_timeout: int = Field(default=3600, ge=1, description="Apify actor timeout in seconds")
    
    # ============== Email ==============
    smtp_server: Optional[str] = Field(default=None, description="SMTP server hostname")
    smtp_port: int = Field(default=587)
    smtp_user: Optional[str] = Field(default=None, description="SMTP user email")
    smtp_password: Optional[str] = Field(default=None, description="SMTP password")
    gmail_client_id: Optional[str] = Field(default=None, description="Gmail OAuth client ID")
    gmail_client_secret: Optional[str] = Field(default=None, description="Gmail OAuth client secret")
    sender_email: Optional[str] = Field(default=None, description="Default sender email address")
    sender_name: str = Field(default="AIJOBAPPLIER", description="Sender name for emails")
    
    # ============== Logging ==============
    log_level: str = Field(default="INFO", pattern="^(DEBUG|INFO|WARNING|ERROR|CRITICAL)$")
    log_format: str = Field(default="json", pattern="^(json|text)$")
    log_file: Optional[str] = Field(default=None, description="Log file path. If None, logs to stdout")
    
    # ============== Observability ==============
    enable_request_logging: bool = Field(default=True)
    enable_exception_middleware: bool = Field(default=True)
    enable_cors: bool = Field(default=True)
    cors_origins: list[str] = Field(default=["http://localhost:3000", "http://localhost:8000"])
    
    # ============== Rate Limiting ==============
    rate_limit_enabled: bool = Field(default=True)
    rate_limit_requests: int = Field(default=100, ge=1)
    rate_limit_period: int = Field(default=60, ge=1, description="Period in seconds")
    
    # ============== Pagination ==============
    default_page_size: int = Field(default=20, ge=1, le=100)
    max_page_size: int = Field(default=100, ge=1)
    
    # ============== Job Scraping ==============
    scrape_batch_size: int = Field(default=50, ge=1, description="Number of jobs to process in one batch")
    job_dedup_days: int = Field(default=30, ge=1, description="Days to keep for deduplication")
    
    # ============== Feature Flags ==============
    enable_email_sending: bool = Field(default=False, description="Enable email sending")
    enable_job_scraping: bool = Field(default=True, description="Enable job scraping")
    enable_ai_processing: bool = Field(default=True, description="Enable AI job processing")
    
    class Config:
        """Pydantic configuration."""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """
    Get cached settings instance.
    
    The cache ensures that settings are only parsed once on first call.
    
    Returns:
        Settings: Application settings
    """
    return Settings()


# Export for convenient import
settings = get_settings()
