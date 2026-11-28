"""
Modelo de base de datos (tabla) para los Usuarios.

Un "modelo" en SQLAlchemy es una clase de Python que representa una tabla:
cada atributo de clase (Column) es una columna de esa tabla, y cada
instancia de la clase representa una FILA de la tabla.
"""

from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.orm import relationship

from app.db.database import Base


class User(Base):
    # __tablename__ define el nombre real de la tabla en la base de datos.
    __tablename__ = "users"

    # Clave primaria: identificador único autoincremental de cada usuario.
    id = Column(Integer, primary_key=True, index=True)

    # Nombre visible del usuario (ej: "Juan Pérez").
    full_name = Column(String(150), nullable=False)

    # Email: lo usamos como "username" para el login.
    # unique=True evita que dos usuarios se registren con el mismo email.
    # index=True acelera las búsquedas por email (que se hacen en cada login).
    email = Column(String(255), unique=True, index=True, nullable=False)

    # Guardamos el HASH de la contraseña, nunca la contraseña real.
    hashed_password = Column(String(255), nullable=False)

    # Permite "desactivar" una cuenta sin borrarla (soft-disable).
    is_active = Column(Boolean, default=True, nullable=False)

    # Marca si el usuario tiene permisos de administrador
    # (por ejemplo, para borrar contenido de otros usuarios).
    is_superuser = Column(Boolean, default=False, nullable=False)

    # Fecha de creación de la cuenta, se llena automáticamente.
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # --- Relaciones ---
    # "relationship" no crea una columna en la tabla; le dice al ORM cómo
    # navegar entre tablas relacionadas usando Python (ej: user.posts).
    # back_populates conecta esta relación con su contraparte en el modelo Post.
    # cascade="all, delete-orphan": si se borra un usuario, se borran sus posts.
    posts = relationship("Post", back_populates="author", cascade="all, delete-orphan")
    comments = relationship("Comment", back_populates="author", cascade="all, delete-orphan")
