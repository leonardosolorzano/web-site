"""
Schemas de Pydantic para el recurso Comment (comentarios de un post).
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.user import UserOut


class CommentBase(BaseModel):
    content: str = Field(min_length=1, max_length=2000)


class CommentCreate(CommentBase):
    """Datos que el cliente envía para crear un comentario nuevo."""

    pass


class CommentOut(CommentBase):
    """Lo que la API devuelve al consultar un comentario."""

    id: int
    post_id: int
    created_at: datetime
    author: UserOut

    model_config = ConfigDict(from_attributes=True)
