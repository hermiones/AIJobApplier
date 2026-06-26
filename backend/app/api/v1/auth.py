"""Authentication endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.auth import get_db_session
from app.schemas.auth import UserLogin, UserRegister, Token
from app.services.auth_service import AuthService
from app.repositories.user_repository import UserRepository

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=Token)
async def register(
    payload: UserRegister,
    session: AsyncSession = Depends(get_db_session),
) -> Token:
    """Register a new user."""
    user_repo = UserRepository(session)
    existing_user = await user_repo.get_by_email(payload.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists",
        )

    auth_service = AuthService(session)
    user = await auth_service.register_user(
        email=payload.email,
        password=payload.password,
        full_name=payload.full_name,
    )
    tokens = auth_service.create_tokens(user)
    return Token(
        access_token=tokens["access_token"],
        token_type=tokens["token_type"],
        expires_at=None,
    )


@router.post("/login", response_model=Token)
async def login(
    payload: UserLogin,
    session: AsyncSession = Depends(get_db_session),
) -> Token:
    """Authenticate user and return tokens."""
    auth_service = AuthService(session)
    user = await auth_service.authenticate_user(payload.email, payload.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    tokens = auth_service.create_tokens(user)
    return Token(
        access_token=tokens["access_token"],
        token_type=tokens["token_type"],
        expires_at=None,
    )
