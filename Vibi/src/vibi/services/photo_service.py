"""Photo business logic."""

from fastapi import HTTPException, UploadFile
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.photo import Photo
from ..models.user import User
from .storage import Storage


async def create_photo(
    db: AsyncSession,
    user: User,
    file: UploadFile,
    caption: str | None,
    storage: Storage,
) -> Photo:
    image_url = await storage.save(file, subdir="photos")
    photo = Photo(user_id=user.id, image_url=image_url, caption=caption or None)
    db.add(photo)
    await db.commit()
    await db.refresh(photo)
    return photo


async def list_photos(db: AsyncSession, user: User) -> list[Photo]:
    res = await db.execute(
        select(Photo)
        .where(Photo.user_id == user.id)
        .order_by(Photo.created_at.desc())
    )
    return list(res.scalars().all())


async def delete_photo(
    db: AsyncSession, user: User, photo_id: int, storage: Storage
) -> None:
    res = await db.execute(
        select(Photo).where(Photo.id == photo_id, Photo.user_id == user.id)
    )
    photo = res.scalar_one_or_none()
    if photo is None:
        raise HTTPException(status_code=404, detail="photo not found")
    storage.delete(photo.image_url)
    await db.delete(photo)
    await db.commit()
