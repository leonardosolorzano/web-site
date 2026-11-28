"""
Modelo de la tabla "users" (usuarios del blog).

Un modelo de SQLAlchemy es una clase Python que representa una tabla:
cada atributo es una columna, y cada instancia de la clase es una FILA.

Reglas de negocio que aplicamos acá:
  - El email es único: dos cuentas no pueden usar el mismo email.
  - NUNCA guardamos la contraseña en texto plano, sino su "hash" bcrypt.
  - is_superuser permite dar permisos de administrador (borrar/editar
    contenido ajeno) sin duplicar roles.
"""

from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import Boolean, DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from blog_fastapi.database import Base


class User(Base):
    __tablename__ = "users"

    # Clave primaria: identificador único, autoincremental.
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    # Nombre visible del usuario (ej: "Ana García").
    full_name: Mapped[str] = mapped_column(String(150), nullable=False)

    # Email: lo usamos como "username" al hacer login.
    # unique=True evita cuentas duplicadas; index=True acelera las búsquedas.
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)

    # Guardamos el HASH de la contraseña, nunca la contraseña real.
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)

    # Permite "desactivar" una cuenta sin borrar sus datos (soft disable).
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    # Permisos de administrador: puede borrar/editar contenido de otros.
    is_superuser: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    # Fecha de creación de la cuenta (se llena sola al insertar).
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )

    # Relaciones: "relationship" no crea columnas; le indica al ORM cómo
    # navegar entre tablas. cascade borra los datos relacionados con el usuario.
    posts: Mapped[list[Post]] = relationship(  # noqa: F821 (forward ref)
        back_populates="author", cascade="all, delete-orphan"
    )
    comments: Mapped[list[Comment]] = relationship(  # noqa: F821 (forward ref)
        back_populates="author", cascade="all, delete-orphan"
    )


# Nota: "Post" y "Comment" son "forward references" (referencias a clases
# definidas en otros archivos). Gracias a `from __future__ import annotations`
# las anotaciones nunca se evalúan en runtime, y SQLAlchemy las resuelve
# cuando todos los modelos están importados (lo hace models/__init__.py),
# evitando imports circulares.
