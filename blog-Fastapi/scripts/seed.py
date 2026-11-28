"""
Script de datos de ejemplo (seed).

Crea:
  - Un usuario admin (admin@example.com / admin12345) con is_superuser=True.
  - Un usuario demo (demo@example.com / demo12345).
  - Un par de posts publicados del usuario demo, con un comentario.

Ejecutar con (desde la raíz del proyecto):
  uv run python scripts/seed.py

Es idempotente: si ya hay datos, no duplica.
"""

import sys
from pathlib import Path

# Aseguramos que el paquete "blog_fastapi" sea importable cuando se ejecuta
# desde cualquier directorio (agrega "src" al path).
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import blog_fastapi.models  # noqa: F401  (registra las tablas)
from blog_fastapi.core.security import hash_password
from blog_fastapi.crud.post import get_post_by_slug
from blog_fastapi.crud.user import get_user_by_email
from blog_fastapi.database import Base, SessionLocal, engine
from blog_fastapi.models.comment import Comment
from blog_fastapi.models.post import Post
from blog_fastapi.models.user import User

ADMIN_EMAIL = "admin@example.com"
DEMO_EMAIL = "demo@example.com"


def seed():
    # Creamos las tablas si no existen (misma idea que el lifespan de la app).
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        # --- Usuario admin ---
        if get_user_by_email(db, ADMIN_EMAIL) is None:
            db.add(
                User(
                    email=ADMIN_EMAIL,
                    full_name="Admin",
                    hashed_password=hash_password("admin12345"),
                    is_superuser=True,
                    is_active=True,
                )
            )
            print(f"  + Usuario admin creado: {ADMIN_EMAIL} / admin12345")

        # --- Usuario demo ---
        demo_user = get_user_by_email(db, DEMO_EMAIL)
        if demo_user is None:
            demo_user = User(
                email=DEMO_EMAIL,
                full_name="Demo User",
                hashed_password=hash_password("demo12345"),
                is_active=True,
            )
            db.add(demo_user)
            db.flush()  # obtiene el id sin hacer commit aún
            print(f"  + Usuario demo creado: {DEMO_EMAIL} / demo12345")

        db.commit()

        # --- Posts de ejemplo ---
        demo_user = get_user_by_email(db, DEMO_EMAIL)
        posts = [
            {
                "title": "Welcome to FastAPI Blog",
                "slug": "welcome-to-fastapi-blog",
                "summary": "An introduction to what you can do with this project.",
                "content": (
                    "This blog is built entirely with FastAPI.\n\n"
                    "You can register, log in, write posts, comment and consume "
                    "the same data through a JSON API at /docs."
                ),
                "is_published": True,
            },
            {
                "title": "Why Python for backend development",
                "slug": "why-python-for-backend-development",
                "summary": "A few reasons why Python keeps winning hearts (and servers).",
                "content": (
                    "FastAPI, SQLAlchemy, type hints and an amazing ecosystem...\n\n"
                    "This demo post shows how pagination and the 'Load more' button work."
                ),
                "is_published": True,
            },
        ]

        for data in posts:
            if get_post_by_slug(db, data["slug"]) is None:
                post = Post(author_id=demo_user.id, **data)
                db.add(post)
                db.flush()

                # Un comentario en el primer post.
                if data["slug"] == posts[0]["slug"]:
                    db.add(
                        Comment(
                            content="Great first post, welcome to the blog!",
                            post_id=post.id,
                            author_id=demo_user.id,
                        )
                    )
                print(f"  + Post creado: {data['title']}")

        db.commit()
        print("\nSeed completado.")
        print("  - admin@example.com / admin12345")
        print("  - demo@example.com   / demo12345")

    finally:
        db.close()


if __name__ == "__main__":
    seed()
