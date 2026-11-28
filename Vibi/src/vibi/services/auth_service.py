"""Auth business logic: registration and authentication."""

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..core.security import create_access_token, create_refresh_token, hash_password, verify_password
from ..models.user import User
from ..schemas.user import UserCreate, UserLogin


async def get_user_by_username(db: AsyncSession, username: str) -> User | None:
    res = await db.execute(select(User).where(User.username == username))
    return res.scalar_one_or_none()


async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    res = await db.execute(select(User).where(User.email == email))
    return res.scalar_one_or_none()


async def register_user(db: AsyncSession, data: UserCreate) -> User:
    if await get_user_by_username(db, data.username):
        raise HTTPException(status_code=409, detail="username already taken")
    if await get_user_by_email(db, data.email):
        raise HTTPException(status_code=409, detail="email already registered")

    user = User(
        username=data.username,
        email=data.email,
        password_hash=hash_password(data.password),
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def authenticate_user(db: AsyncSession, data: UserLogin) -> User:
    user = await get_user_by_email(db, data.identifier)
    if user is None:
        user = await get_user_by_username(db, data.identifier)
    if user is None or not verify_password(data.password, user.password_hash):
        # Intentionally generic to avoid leaking which field was wrong.
        raise HTTPException(status_code=401, detail="incorrect credentials")
    return user


def issue_tokens(user: User) -> tuple[str, str]:
    """Return ``(access_token, refresh_token)`` for the given user."""
    return create_access_token(user.id), create_refresh_token(user.id)
