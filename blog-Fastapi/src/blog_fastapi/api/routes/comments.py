"""
Endpoints de la API REST para los Comentarios de un post.

Rutas anidadas bajo un post específico, ej:
  GET    /api/posts/mi-primer-post/comments
  POST   /api/posts/mi-primer-post/comments
  DELETE /api/posts/mi-primer-post/comments/{comment_id}
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from blog_fastapi.api.deps import get_current_active_user
from blog_fastapi.crud.comment import (
    create_comment,
    delete_comment,
    get_comment_by_id,
    get_comments_by_post,
)
from blog_fastapi.crud.post import get_post_by_slug
from blog_fastapi.database import get_db
from blog_fastapi.models.post import Post
from blog_fastapi.models.user import User
from blog_fastapi.schemas.comment import CommentCreate, CommentOut
from blog_fastapi.services.permissions import can_manage_comment

router = APIRouter(prefix="/posts/{slug}/comments", tags=["Comments"])


def _get_published_post_or_404(db: Session, slug: str) -> Post:
    """Busca un post publicado por slug, o lanza 404 si no existe."""
    post = get_post_by_slug(db, slug=slug)
    if post is None or not post.is_published:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return post


@router.get("", response_model=list[CommentOut])
def list_comments(slug: str, db: Session = Depends(get_db)):
    """Lista todos los comentarios de un post. No requiere autenticación."""
    post = _get_published_post_or_404(db, slug)
    return get_comments_by_post(db, post_id=post.id)


@router.post("", response_model=CommentOut, status_code=status.HTTP_201_CREATED)
def add_comment(
    slug: str,
    comment_in: CommentCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Crea un comentario nuevo en el post indicado (requiere login)."""
    post = _get_published_post_or_404(db, slug)
    return create_comment(db, comment_in=comment_in, post=post, author=current_user)


@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_comment(
    slug: str,
    comment_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """
    Borra un comentario. Solo el autor del comentario (o un admin) puede hacerlo.
    """
    # Verificamos primero que el post exista (evita "adivinar" ids válidos).
    _get_published_post_or_404(db, slug)

    comment = get_comment_by_id(db, comment_id=comment_id)
    # También verificamos que el comentario pertenezca de verdad a ese post.
    if comment is None or comment.post.slug != slug:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")

    if not can_manage_comment(current_user, comment):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to delete this comment",
        )

    delete_comment(db, db_comment=comment)
