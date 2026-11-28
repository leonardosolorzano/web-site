"""
Paquete de modelos.

Importamos aquí TODOS los modelos para que, al hacer create_all() o usar
cualquier relación, SQLAlchemy ya conozca las tablas (User, Post, Comment).
Sin este import, SQLAlchemy no sabría qué tablas crear.
"""

from blog_fastapi.models.comment import Comment  # noqa: F401
from blog_fastapi.models.post import Post  # noqa: F401
from blog_fastapi.models.user import User  # noqa: F401
