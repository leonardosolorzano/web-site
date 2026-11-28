"""
Modelo de la tabla "comments" (comentarios de un post).

Cada comentario pertenece a un post (post_id) y fue escrito por un usuario
(author_id). Dos llaves foráneas, como corresponde a una relación N:1.
"""

from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from blog_fastapi.database import Base


class Comment(Base):
    __tablename__ = "comments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    content: Mapped[str] = mapped_column(Text, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )

    # Llaves foráneas hacia el post y el autor del comentario.
    post_id: Mapped[int] = mapped_column(ForeignKey("posts.id"), nullable=False, index=True)
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)

    # Relaciones inversas: permite hacer "comment.post" o "comment.author".
    post: Mapped[Post] = relationship(back_populates="comments")  # noqa: F821 (forward ref)
    author: Mapped[User] = relationship(back_populates="comments")  # noqa: F821 (forward ref)
