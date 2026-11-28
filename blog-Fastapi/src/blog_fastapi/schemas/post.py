"""
Schemas de Pydantic para el recurso Post.

  - PostBase:   campos comunes.
  - PostCreate: datos para crear un post.
  - PostUpdate: datos para actualizarlo (PATCH parcial).
  - PostOut:    post completo que devuelve la API (incluye al autor).
  - PostListOut: versión liviana para listados (sin el content completo,
    para respuestas más rápidas al listar muchos posts).
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from blog_fastapi.schemas.user import UserOut


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    summary: str | None = Field(default=None, max_length=500)
    content: str = Field(min_length=1)


class PostCreate(PostBase):
    """Datos para crear un post nuevo. Si no se indica, se crea como borrador."""

    is_published: bool = False


class PostUpdate(BaseModel):
    """Datos para actualizar un post. Todo opcional (permite PATCH parcial)."""

    title: str | None = Field(default=None, min_length=1, max_length=255)
    summary: str | None = Field(default=None, max_length=500)
    content: str | None = Field(default=None, min_length=1)
    is_published: bool | None = None


class PostOut(PostBase):
    """Post completo que devuelve la API."""

    id: int
    slug: str
    is_published: bool
    created_at: datetime
    updated_at: datetime | None = None

    # Anidamos el schema del autor: la API incluye también los datos públicos
    # del autor (sin su contraseña, porque UserOut nunca la expone).
    author: UserOut

    model_config = ConfigDict(from_attributes=True)


class PostListOut(BaseModel):
    """
    Schema liviano para LISTADOS: no incluye el "content" completo,
    así la respuesta es más rápida al listar muchos posts.
    """

    id: int
    title: str
    slug: str
    summary: str | None
    is_published: bool
    created_at: datetime
    author: UserOut

    model_config = ConfigDict(from_attributes=True)


class PostPage(BaseModel):
    """
    Envoltorio del listado paginado de posts. Es lo que devuelve
    GET /api/posts, y lo que consume el frontend ("load more").
    """

    posts: list[PostListOut]
    total: int
    skip: int
    limit: int
    has_more: bool
