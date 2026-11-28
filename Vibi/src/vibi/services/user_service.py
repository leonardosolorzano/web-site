"""User profile business logic."""

from fastapi import UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.user import User
from ..schemas.user import UserUpdate
from .auth_service import get_user_by_email, get_user_by_username
from .storage import Storage


async def update_user(db: AsyncSession, user: User, data: UserUpdate) -> User:
    if data.username is not None and data.username != user.username:
        existing = await get_user_by_username(db, data.username)
        if existing is not None and existing.id != user.id:
            raise _conflict("username already taken")
        user.username = data.username

    if data.email is not None and data.email != user.email:
        existing = await get_user_by_email(db, data.email)
        if existing is not None and existing.id != user.id:
            raise _conflict("email already registered")
        user.email = data.email

    await db.commit()
    await db.refresh(user)
    return user


async def update_profile_image(
    db: AsyncSession, user: User, file: UploadFile, storage: Storage
) -> User:
    if user.profile_image_url:
        storage.delete(user.profile_image_url)

    user.profile_image_url = await storage.save(file, subdir="profiles")
    await db.commit()
    await db.refresh(user)
    return user


def _conflict(detail: str):
    from fastapi import HTTPException

    return HTTPException(status_code=409, detail=detail)
