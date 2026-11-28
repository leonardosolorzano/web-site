"""
Funciones CRUD para el modelo Post (incluye generación de slugs).
"""

import re
import unicodedata

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from blog_fastapi.models.post import Post
from blog_fastapi.models.user import User
from blog_fastapi.schemas.post import PostCreate, PostUpdate


def _slugify(title: str) -> str:
    """
    Convierte un título en un "slug" apto para URL.
    Ej: "¡Hola, Mundo!" -> "hola-mundo"

    Pasos:
      1. Normalizamos vocales con tilde (á->a, ñ->n, etc.) para que el slug
         no tenga caracteres raros en la URL.
      2. Minúsculas.
      3. Reemplazamos cualquier caracter que no sea letra/número por un guión.
      4. Limpiamos guiones repetidos y al inicio/final.
    """
    # NFD separa la letra de su tilde; "ignore" quita la tilde (á -> a).
    normalized = unicodedata.normalize("NFKD", title)
    ascii_title = "".join(c for c in normalized if not unicodedata.combining(c))

    slug = ascii_title.lower().strip()
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    slug = re.sub(r"-{2,}", "-", slug).strip("-")
    return slug or "post"


def _generate_unique_slug(db: Session, title: str, exclude_post_id: int | None = None) -> str:
    """
    Genera un slug único. Si el slug base ya existe, agrega un sufijo
    numérico (-2, -3, ...) hasta encontrar uno libre.
    """
    base_slug = _slugify(title)
    slug = base_slug
    counter = 2

    while True:
        query = select(Post).where(Post.slug == slug)
        # Al editar un post, excluimos el propio post de la comprobación
        # (si no, siempre chocaría consigo mismo).
        if exclude_post_id is not None:
            query = query.where(Post.id != exclude_post_id)

        if db.scalars(query).first() is None:
            return slug

        slug = f"{base_slug}-{counter}"
        counter += 1


def get_post_by_id(db: Session, post_id: int) -> Post | None:
    return db.scalars(select(Post).where(Post.id == post_id)).first()


def get_post_by_slug(db: Session, slug: str) -> Post | None:
    return db.scalars(select(Post).where(Post.slug == slug)).first()


def get_posts(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    only_published: bool = True,
    author_id: int | None = None,
) -> list[Post]:
    """
    Lista posts con paginación (skip/limit).
      - skip: cuántos registros saltar (para la página N).
      - limit: cuántos devolver como máximo.
      - only_published: solo posts publicados (para el público).
      - author_id: filtrar por autor (perfil público de un usuario).
    """
    query = select(Post)
    if only_published:
        query = query.where(Post.is_published.is_(True))
    if author_id is not None:
        query = query.where(Post.author_id == author_id)
    # order_by desc: los posts más nuevos primero.
    query = query.order_by(Post.created_at.desc()).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def count_posts(db: Session, only_published: bool = True, author_id: int | None = None) -> int:
    """Cuenta cuántos posts cumplen el filtro (usado para saber si hay más)."""
    query = select(func.count(Post.id))
    if only_published:
        query = query.where(Post.is_published.is_(True))
    if author_id is not None:
        query = query.where(Post.author_id == author_id)
    return db.scalar(query)


def create_post(db: Session, post_in: PostCreate, author: User) -> Post:
    """Crea un post nuevo. El autor se toma del usuario autenticado."""
    slug = _generate_unique_slug(db, post_in.title)
    db_post = Post(
        title=post_in.title,
        slug=slug,
        summary=post_in.summary,
        content=post_in.content,
        is_published=post_in.is_published,
        author_id=author.id,
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


def update_post(db: Session, db_post: Post, post_in: PostUpdate) -> Post:
    """Actualiza un post con datos parciales. Regenera el slug si cambió el título."""
    update_data = post_in.model_dump(exclude_unset=True)

    # Si el título cambió, regeneramos el slug para que siga siendo coherente.
    if "title" in update_data and update_data["title"] != db_post.title:
        update_data["slug"] = _generate_unique_slug(
            db, update_data["title"], exclude_post_id=db_post.id
        )

    for field, value in update_data.items():
        setattr(db_post, field, value)

    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


def delete_post(db: Session, db_post: Post) -> None:
    """Borra un post definitivamente."""
    db.delete(db_post)
    db.commit()
