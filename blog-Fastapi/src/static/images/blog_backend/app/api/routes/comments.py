"""
Endpoints CRUD para los Comentarios de un post.

Diseñamos estas rutas "anidadas" bajo un post específico, ej:
  GET    /api/posts/mi-primer-post/comments
  POST   /api/posts/mi-primer-post/comments
  DELETE /api/posts/mi-primer-post/comments/{comment_id}
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_active_user
from app.crud.comment import (
    create_comment,
    delete_comment,
    get_comment_by_id,
    get_comments_by_post,
)
from app.crud.post import get_post_by_slug
from app.db.database import get_db
from app.models.user import User
from app.schemas.comment import CommentCreate, CommentOut

router = APIRouter(prefix="/posts/{slug}/comments", tags=["Comentarios"])


def _get_published_post_or_404(db: Session, slug: str):
    """Busca un post publicado por slug, o lanza 404 si no existe."""
    post = get_post_by_slug(db, slug=slug)
    if post is None or not post.is_published:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post no encontrado")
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
    current_user: User = Depends(get_current_active_user),  # Hay que estar logueado para comentar.
    db: Session = Depends(get_db),
):
    """Crea un comentario nuevo en el post indicado."""
    post = _get_published_post_or_404(db, slug)
    return create_comment(db, comment_in=comment_in, post=post, author=current_user)


@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_comment(
    slug: str,
    comment_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Borra un comentario. Solo el autor del comentario (o un admin) puede hacerlo."""
    # Verificamos que el post exista (evita adivinar comment_ids de posts inexistentes).
    _get_published_post_or_404(db, slug)

    comment = get_comment_by_id(db, comment_id=comment_id)
    if comment is None or comment.post.slug != slug:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comentario no encontrado")

    if comment.author_id != current_user.id and not current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tenés permiso para borrar este comentario",
        )

    delete_comment(db, db_comment=comment)
