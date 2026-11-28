"""
Endpoints de la API REST para los Posts.

Reglas de negocio:
  - Cualquiera (sin login) puede LISTAR y VER posts publicados.
  - Solo un usuario autenticado puede CREAR posts.
  - Solo el AUTOR del post (o un superusuario) puede EDITARLO o BORRARLO.
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from blog_fastapi.crud.post import (
    count_posts,
    create_post,
    delete_post,
    get_post_by_slug,
    get_posts,
    update_post,
)
from blog_fastapi.database import get_db
from blog_fastapi.models.post import Post
from blog_fastapi.models.user import User
from blog_fastapi.schemas.post import PostCreate, PostOut, PostPage, PostUpdate

from blog_fastapi.api.deps import get_current_active_user
from blog_fastapi.services.permissions import can_manage_post

router = APIRouter(prefix="/posts", tags=["Posts"])


@router.get("", response_model=PostPage)
def list_posts(
    # Query(...) define parámetros de URL, ej: /api/posts?skip=0&limit=10
    skip: int = Query(default=0, ge=0, description="Cuántos posts saltar (paginación)"),
    limit: int = Query(default=5, ge=1, le=50, description="Máximo de posts a devolver"),
    db: Session = Depends(get_db),
):
    """
    Lista pública de posts PUBLICADOS, del más reciente al más viejo.

    Devuelve un objeto paginado:
      { "posts": [...], "total": N, "skip": S, "limit": L, "has_more": bool }

    "has_more" indica si hay más páginas (usado por el botón "Load More").
    """
    posts = get_posts(db, skip=skip, limit=limit, only_published=True)
    total = count_posts(db, only_published=True)
    has_more = skip + limit < total
    return {"posts": posts, "total": total, "skip": skip, "limit": limit, "has_more": has_more}


@router.get("/{slug}", response_model=PostOut)
def get_post(slug: str, db: Session = Depends(get_db)):
    """
    Devuelve un post específico por su slug (URL amigable).
    Ej: GET /api/posts/mi-primer-post
    """
    post = get_post_by_slug(db, slug=slug)
    if post is None or not post.is_published:
        # 404 tanto si no existe COMO si es un borrador, para no revelar la
        # existencia de borradores ajenos.
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return post


@router.post("", response_model=PostOut, status_code=status.HTTP_201_CREATED)
def create_new_post(
    post_in: PostCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """
    Crea un post nuevo. El autor es SIEMPRE el usuario autenticado
    (no se puede crear un post "a nombre de otro").
    """
    return create_post(db, post_in=post_in, author=current_user)


def _get_owned_post_or_404(db: Session, slug: str, current_user: User) -> Post:
    """
    Helper (no es un endpoint) que:
      1. Busca el post por slug (404 si no existe).
      2. Verifica que el usuario actual sea el autor o un superusuario
         (403 si no tiene permiso).
    Lo reutilizamos en update y delete para no repetir código (DRY).
    """
    post = get_post_by_slug(db, slug=slug)
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")

    if not can_manage_post(current_user, post):
        # 403 = "Forbidden": autenticado, pero sin permiso para esta acción
        # (distinto del 401, que sería "no autenticado").
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to modify this post",
        )
    return post


@router.put("/{slug}", response_model=PostOut)
def update_existing_post(
    slug: str,
    post_in: PostUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Actualiza un post. Solo el autor (o un admin) puede hacerlo."""
    post = _get_owned_post_or_404(db, slug=slug, current_user=current_user)
    return update_post(db, db_post=post, post_in=post_in)


@router.delete("/{slug}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_post(
    slug: str,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """
    Borra un post. Solo el autor (o un admin) puede hacerlo.
    204 No Content: operación exitosa, sin cuerpo en la respuesta.
    """
    post = _get_owned_post_or_404(db, slug=slug, current_user=current_user)
    delete_post(db, db_post=post)
    # No retornamos nada: con 204 el cuerpo debe ir vacío.
