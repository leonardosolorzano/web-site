"""
Reglas de permisos sobre contenido, compartidas entre la API REST y la web.

¿Por qué un módulo aparte? La API (/api/*) y las páginas web (/padres) aplican
la misma regla: "solo el autor o un superusuario puede modificar/borrar". Antes
esa condición se repetía en cada ruta; ahora se define UNA vez y se reutiliza.
"""

from blog_fastapi.models.comment import Comment
from blog_fastapi.models.post import Post
from blog_fastapi.models.user import User


def can_manage_post(current_user: User, post: Post) -> bool:
    """True si el usuario es el autor del post o tiene permisos de superusuario."""
    return current_user.id == post.author_id or current_user.is_superuser


def can_manage_comment(current_user: User, comment: Comment) -> bool:
    """True si el usuario es el autor del comentario o tiene permisos de superusuario."""
    return current_user.id == comment.author_id or current_user.is_superuser
