"""
Endpoints CRUD para los Posts del blog.

Reglas de negocio que aplicamos aquí:
  - Cualquiera (sin login) puede LISTAR y VER posts publicados.
  - Solo un usuario autenticado puede CREAR posts.
  - Solo el AUTOR del post (o un superusuario) puede EDITARLO o BORRARLO.
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_active_user
from app.crud.post import (
    create_post,
    delete_post,
    get_post_by_slug,
    get_posts,
    update_post,
)
from app.db.database import get_db
from app.models.user import User
from app.schemas.post import PostCreate, PostListOut, PostOut, PostUpdate

router = APIRouter(prefix="/posts", tags=["Posts"])


@router.get("", response_model=list[PostListOut])
def list_posts(
    # Query(...) define parámetros que llegan en la URL, ej: /posts?skip=0&limit=10
    # ge=0 (greater or equal) y le=100 (less or equal) validan el rango permitido.
    skip: int = Query(default=0, ge=0, description="Cuántos posts saltar (paginación)"),
    limit: int = Query(default=20, ge=1, le=100, description="Máximo de posts a devolver"),
    db: Session = Depends(get_db),
):
    """
    Lista pública de posts PUBLICADOS, ordenados del más reciente al más viejo.
    No requiere autenticación: cualquier visitante del blog puede consultarla.
    """
    return get_posts(db, skip=skip, limit=limit, only_published=True)


@router.get("/{slug}", response_model=PostOut)
def get_post(slug: str, db: Session = Depends(get_db)):
    """
    Devuelve un post específico por su "slug" (identificador amigable de URL).
    Ej: GET /api/posts/mi-primer-post
    """
    post = get_post_by_slug(db, slug=slug)
    if post is None or not post.is_published:
        # Devolvemos 404 tanto si no existe COMO si existe pero no está
        # publicado, para no revelar la existencia de borradores ajenos.
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post no encontrado")
    return post


@router.post("", response_model=PostOut, status_code=status.HTTP_201_CREATED)
def create_new_post(
    post_in: PostCreate,
    current_user: User = Depends(get_current_active_user),  # Exige estar logueado.
    db: Session = Depends(get_db),
):
    """
    Crea un post nuevo. El autor siempre es el usuario autenticado
    (no se puede "crear un post a nombre de otro usuario").
    """
    return create_post(db, post_in=post_in, author=current_user)


def _get_owned_post_or_404(db: Session, slug: str, current_user: User):
    """
    Función auxiliar (no es un endpoint) que:
      1. Busca el post por slug.
      2. Verifica que exista (si no, 404).
      3. Verifica que el usuario actual sea el dueño o un superusuario (si no, 403).
    La reutilizamos en update y delete para no repetir código (principio DRY).
    """
    post = get_post_by_slug(db, slug=slug)
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post no encontrado")

    if post.author_id != current_user.id and not current_user.is_superuser:
        # 403 = "Forbidden": el usuario está autenticado, pero no tiene
        # permiso para esta acción específica (distinto de 401).
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tenés permiso para modificar este post",
        )
    return post


@router.patch("/{slug}", response_model=PostOut)
def update_existing_post(
    slug: str,
    post_in: PostUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Actualiza parcialmente un post. Solo el autor (o un admin) puede hacerlo."""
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
    204 No Content: la operación fue exitosa y no hay nada que devolver.
    """
    post = _get_owned_post_or_404(db, slug=slug, current_user=current_user)
    delete_post(db, db_post=post)
    # No hacemos "return" nada: con 204 el cuerpo de la respuesta debe ir vacío.
