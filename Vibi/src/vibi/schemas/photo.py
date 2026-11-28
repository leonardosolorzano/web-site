"""Photo-related schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PhotoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    image_url: str
    caption: str | None = None
    created_at: datetime
    user_id: int


class PhotoCaptionUpdate(BaseModel):
    caption: str | None = Field(None, max_length=2000)
