# AIJOBAPPLIER

AIJOBAPPLIER is an AI-powered job application agent designed to automate job scraping, scoring, outreach, and application tracking.

## Architecture

- Backend: FastAPI + SQLAlchemy + Alembic + Celery
- Database: PostgreSQL
- Cache/Queue: Redis
- AI: LiteLLM / Gemini Flash
- Scraper: Apify
- Frontend: Next.js + TypeScript + TailwindCSS
- Containerization: Docker + Docker Compose

## Backend

The backend code lives in `backend/`.

### Start backend locally

1. Copy `.env.example` to `backend/.env` and update variables.
2. Install dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```
3. Run the app:
   ```bash
   uvicorn app.main:app --reload --port 8000 --host 0.0.0.0
   ```

### API

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/profile`
- `PUT /api/v1/profile`
- `POST /api/v1/jobs/scrape`
- `GET /api/v1/jobs`
- `GET /api/v1/jobs/{id}`
- `PATCH /api/v1/jobs/{id}`
- `POST /api/v1/applications`
- `GET /api/v1/applications`
- `POST /api/v1/emails/send`
- `GET /api/v1/emails/logs`
- `GET /api/v1/dashboard/stats`

## Deployment

Use `docker-compose up --build` to launch the full stack.

## Notes

- The frontend is a minimal Next.js starter in `frontend/`.
- The backend includes an Apify scraper service, AI service, LangGraph workflow stub, and Celery task definitions.
