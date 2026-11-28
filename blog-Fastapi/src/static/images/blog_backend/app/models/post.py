"""
Modelo de base de datos (tabla) para los Posts del blog.
"""

from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.db.database import Base


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)

    # Título del post.
    title = Column(String(255), nullable=False, index=True)

    # "slug" es la versión del título apta para usar en una URL,
    # ej: "Mi Primer Post" -> "mi-primer-post". unique=True evita duplicados.
    slug = Column(String(255), unique=True, index=True, nullable=False)

    # Resumen corto que se muestra en listados (opcional).
    summary = Column(String(500), nullable=True)

    # Contenido completo del post. Usamos Text (no String) porque puede
    # ser un texto largo sin límite fijo de caracteres.
    content = Column(Text, nullable=False)

    # Indica si el post ya está publicado (visible públicamente) o es un
    # borrador que solo el autor puede ver.
    is_published = Column(Boolean, default=False, nullable=False)

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    # onupdate hace que este campo se actualice SOLO cuando se modifica la fila.
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # --- Relación con el autor ---
    # ForeignKey crea la columna "author_id" que apunta al id de un usuario
    # en la tabla "users". Esto es lo que en bases de datos relacionales
    # se llama una "llave foránea" (foreign key).
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # relationship nos permite acceder a post.author (objeto User completo)
    # sin tener que hacer una consulta SQL manual.
    author = relationship("User", back_populates="posts")

    # Un post puede tener muchos comentarios.
    comments = relationship(
        "Comment", back_populates="post", cascade="all, delete-orphan"
    )
