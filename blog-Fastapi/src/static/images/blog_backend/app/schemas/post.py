"""
Schemas de Pydantic para el recurso Post (entrada de blog).
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.user import UserOut


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    summary: str | None = Field(default=None, max_length=500)
    content: str = Field(min_length=1)


class PostCreate(PostBase):
    """
    Datos que el cliente envía para crear un post nuevo.
    is_published es opcional: si no se manda, el post se crea como borrador.
    """

    is_published: bool = False


class PostUpdate(BaseModel):
    """
    Datos para actualizar un post existente.
    Todo opcional, para permitir actualizaciones parciales (PATCH).
    """

    title: str | None = Field(default=None, min_length=1, max_length=255)
    summary: str | None = Field(default=None, max_length=500)
    content: str | None = Field(default=None, min_length=1)
    is_published: bool | None = None


class PostOut(PostBase):
    """Lo que la API devuelve al consultar un post."""

    id: int
    slug: str
    is_published: bool
    created_at: datetime
    updated_at: datetime | None = None

    # Anidamos el schema del autor: cuando la API devuelva un post,
    # incluirá también los datos públicos del autor (sin su contraseña).
    author: UserOut

    model_config = ConfigDict(from_attributes=True)


class PostListOut(BaseModel):
    """
    Schema liviano para LISTADOS de posts (no incluye el "content" completo,
    para que la respuesta sea más rápida y liviana al listar muchos posts).
    """

    id: int
    title: str
    slug: str
    summary: str | None
    is_published: bool
    created_at: datetime
    author: UserOut

    model_config = ConfigDict(from_attributes=True)
