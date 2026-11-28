"""
Modelo de base de datos (tabla) para los Comentarios de un post.
"""

from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Text
from sqlalchemy.orm import relationship

from app.db.database import Base


class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)

    # Contenido del comentario.
    content = Column(Text, nullable=False)

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Llave foránea hacia el post al que pertenece este comentario.
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False)
    # Llave foránea hacia el usuario que escribió el comentario.
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Relaciones inversas, para poder hacer comment.post o comment.author.
    post = relationship("Post", back_populates="comments")
    author = relationship("User", back_populates="comments")
