"""
Capa de servicios: lógica de aplicación para las PÁGINAS WEB.

¿Por qué existe esta capa?
  - Las rutas que renderizan HTML necesitan armar "contextos" (diccionarios
    listos para los templates) y aplicar reglas como "¿puede el usuario
    actual editar este post?".
  - Separar esa lógica de las rutas mantiene las rutas cortas y las reglas
    de presentación fáciles de probar/reutilizar.

Las rutas de la API REST (JSON) usan directamente la capa CRUD porque el
cliente hace esa composición por su cuenta.
"""

from datetime import datetime
from typing import Any

from sqlalchemy.orm import Session

from blog_fastapi.crud.post import count_posts, get_posts
from blog_fastapi.models.comment import Comment
from blog_fastapi.models.post import Post
from blog_fastapi.models.user import User
from blog_fastapi.services.permissions import can_manage_comment, can_manage_post

# Lista fija para formatear fechas en inglés, igual que en home.js.
_MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]


def format_datetime(dt: datetime | None = None) -> str:
    """Formatea una fecha para mostrarla en pantalla, ej: 'January 3, 2026'."""
    if dt is None:
        return ""
    # Si la fecha viene con timezone y es naive, asumimos UTC para no romper.
    return f"{_MONTHS[dt.month - 1]} {dt.day}, {dt.year}"


def post_to_dict(post: Post, current_user: User | None = None) -> dict[str, Any]:
    """
    Convierte un Post (objeto SQLAlchemy) en un dict apto para templates,
    sin exponer datos internos y agregando campos de presentación.
    """
    is_owner = current_user is not None and can_manage_post(current_user, post)
    return {
        "id": post.id,
        "slug": post.slug,
        "title": post.title,
        "summary": post.summary,
        "content": post.content,
        "is_published": post.is_published,
        "created_at": format_datetime(post.created_at),
        "author_id": post.author_id,
        "author_name": post.author.full_name,
        "can_manage": is_owner,
    }


def comment_to_dict(comment: Comment, current_user: User | None = None) -> dict[str, Any]:
    """Convierte un Comment en un dict listo para templates."""
    is_owner = current_user is not None and can_manage_comment(current_user, comment)
    return {
        "id": comment.id,
        "content": comment.content,
        "created_at": format_datetime(comment.created_at),
        "author_id": comment.author_id,
        "author_name": comment.author.full_name,
        "can_delete": is_owner,
        "slug": comment.post.slug,
    }


def get_home_page(
    db: Session, skip: int = 0, limit: int = 5, *, current_user: User | None = None
) -> dict:
    """
    Arma el contexto de la página principal: primera página de posts
    publicados + metadatos de paginación (para el botón "Load more").
    """
    posts = get_posts(db, skip=skip, limit=limit, only_published=True)
    total = count_posts(db, only_published=True)
    return {
        "posts": [post_to_dict(p, current_user) for p in posts],
        "total": total,
        "skip": skip,
        "limit": limit,
        "has_more": skip + limit < total,
    }


def get_user_posts_page(db: Session, author_id: int, skip: int = 0, limit: int = 5) -> dict:
    """Posts publicados de un autor específico (perfil público)."""
    posts = get_posts(db, skip=skip, limit=limit, only_published=True, author_id=author_id)
    total = count_posts(db, only_published=True, author_id=author_id)
    return {
        "posts": [post_to_dict(p) for p in posts],
        "total": total,
        "skip": skip,
        "limit": limit,
        "has_more": skip + limit < total,
    }
