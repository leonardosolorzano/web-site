"""Photo endpoints: create, list, delete."""

from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from ..core.database import get_db
from ..deps import get_current_user, get_storage
from ..models.user import User
from ..schemas.common import Message
from ..schemas.photo import PhotoOut
from ..services import photo_service
from ..services.storage import Storage

router = APIRouter(prefix="/photos", tags=["photos"])


@router.post("", response_model=PhotoOut, status_code=201)
async def create_photo(
    file: UploadFile = File(...),
    caption: str | None = Form(None, max_length=2000),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
    storage: Storage = Depends(get_storage),
):
    return await photo_service.create_photo(db, current_user, file, caption, storage)


@router.get("", response_model=list[PhotoOut])
async def list_photos(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await photo_service.list_photos(db, current_user)


@router.delete("/{photo_id}", response_model=Message)
async def delete_photo(
    photo_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
    storage: Storage = Depends(get_storage),
) -> Message:
    await photo_service.delete_photo(db, current_user, photo_id, storage)
    return Message(message="photo deleted")
