"""
Modelo de la tabla "posts" (entradas del blog).

Campos importantes:
  - slug: versión del título apta para URLs (ej: "Mi Primer Post"
    -> "mi-primer-post"). unique=True evita URLs duplicadas.
  - is_published: si es False, el post es un borrador (solo visible para su autor).
"""

from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from blog_fastapi.database import Base


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)

    # Slug único para URLs amigables: /posts/mi-primer-post.
    slug: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)

    # Resumen corto para listados (opcional).
    summary: Mapped[str | None] = mapped_column(String(500), nullable=True)

    # Contenido completo. Usamos Text (no String) porque puede ser un texto largo.
    content: Mapped[str] = mapped_column(Text, nullable=False)

    # Publicado (visible para todos) o borrador (visible solo para el autor).
    is_published: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
    # onupdate actualiza el campo SOLO cuando la fila se modifica.
    updated_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
    )

    # ForeignKey: crea la columna author_id que apunta a users.id.
    # Esta es la "llave foránea" que relaciona cada post con su autor.
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)

    # relationship permite acceder a "post.author" (objeto User completo)
    # sin escribir consultas SQL manuales.
    author: Mapped[User] = relationship(back_populates="posts")  # noqa: F821 (forward ref)

    # Un post puede tener muchos comentarios (borrados cuando se borra el post).
    comments: Mapped[list[Comment]] = relationship(  # noqa: F821 (forward ref)
        back_populates="post", cascade="all, delete-orphan"
    )
