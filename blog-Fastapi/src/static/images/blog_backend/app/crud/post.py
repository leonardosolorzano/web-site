"""
Funciones CRUD para el modelo Post.
"""

import re

from sqlalchemy.orm import Session

from app.models.post import Post
from app.models.user import User
from app.schemas.post import PostCreate, PostUpdate


def _slugify(title: str) -> str:
    """
    Convierte un título en un "slug" apto para URL.
    Ej: "¡Hola, Mundo!" -> "hola-mundo"

    Pasos:
      1. Pasamos todo a minúsculas.
      2. Reemplazamos cualquier caracter que NO sea letra/número por un guión.
      3. Quitamos guiones repetidos y guiones al principio/final.
    """
    slug = title.lower().strip()
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    slug = re.sub(r"-{2,}", "-", slug).strip("-")
    return slug or "post"


def _generate_unique_slug(db: Session, title: str, exclude_post_id: int | None = None) -> str:
    """
    Genera un slug único para un post. Si el slug base ya existe,
    le agrega un sufijo numérico (-2, -3, etc.) hasta encontrar uno libre.
    """
    base_slug = _slugify(title)
    slug = base_slug
    counter = 2

    while True:
        query = db.query(Post).filter(Post.slug == slug)
        # Al editar un post, excluimos el propio post de la comprobación
        # (si no, siempre "chocaría" consigo mismo).
        if exclude_post_id is not None:
            query = query.filter(Post.id != exclude_post_id)

        if query.first() is None:
            return slug

        slug = f"{base_slug}-{counter}"
        counter += 1


def get_post_by_id(db: Session, post_id: int) -> Post | None:
    return db.query(Post).filter(Post.id == post_id).first()


def get_post_by_slug(db: Session, slug: str) -> Post | None:
    return db.query(Post).filter(Post.slug == slug).first()


def get_posts(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    only_published: bool = True,
) -> list[Post]:
    """
    Lista posts con paginación simple (skip/limit).
      - skip: cuántos registros saltar (para la página N).
      - limit: cuántos registros devolver como máximo.
      - only_published: si True, solo trae posts publicados (para el público).
    """
    query = db.query(Post)
    if only_published:
        query = query.filter(Post.is_published.is_(True))
    # order_by con "desc" para mostrar los posts más nuevos primero.
    query = query.order_by(Post.created_at.desc())
    return query.offset(skip).limit(limit).all()


def create_post(db: Session, post_in: PostCreate, author: User) -> Post:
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
    db.delete(db_post)
    db.commit()
