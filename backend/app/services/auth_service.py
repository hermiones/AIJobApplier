"""Authentication and user management service."""

from datetime import timedelta
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
)
from app.models import User
from app.repositories.user_repository import UserRepository


class AuthService:
    """Service for authentication workflows."""

    def __init__(self, session: AsyncSession):
        self.session = session
        self.user_repo = UserRepository(session)

    async def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Authenticate a user by email and password."""
        user = await self.user_repo.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user

    async def register_user(self, email: str, password: str, full_name: str) -> User:
        """Create a new user and persist it."""
        hashed_password_value = hash_password(password)
        user = User(
            email=email,
            hashed_password=hashed_password_value,
            full_name=full_name,
            is_active=True,
            is_superuser=False,
        )
        return await self.user_repo.create_user(user)

    def create_tokens(self, user: User) -> dict[str, str]:
        """Create access and refresh tokens for a user."""
        access_token_expires = timedelta(minutes=30)
        access_token = create_access_token(
            data={"sub": str(user.id)},
            expires_delta=access_token_expires,
        )
        refresh_token = create_refresh_token({"sub": str(user.id)})
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
        }
