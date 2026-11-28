"""
Funciones CRUD para el modelo Comment.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from blog_fastapi.models.comment import Comment
from blog_fastapi.models.post import Post
from blog_fastapi.models.user import User
from blog_fastapi.schemas.comment import CommentCreate


def get_comment_by_id(db: Session, comment_id: int) -> Comment | None:
    return db.scalars(select(Comment).where(Comment.id == comment_id)).first()


def get_comments_by_post(db: Session, post_id: int) -> list[Comment]:
    """Lista todos los comentarios de un post, del más viejo al más nuevo."""
    query = select(Comment).where(Comment.post_id == post_id).order_by(Comment.created_at.asc())
    return list(db.scalars(query).all())


def create_comment(db: Session, comment_in: CommentCreate, post: Post, author: User) -> Comment:
    """Crea un comentario nuevo asociado a un post y a su autor."""
    db_comment = Comment(
        content=comment_in.content,
        post_id=post.id,
        author_id=author.id,
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment


def delete_comment(db: Session, db_comment: Comment) -> None:
    """Borra un comentario definitivamente."""
    db.delete(db_comment)
    db.commit()
