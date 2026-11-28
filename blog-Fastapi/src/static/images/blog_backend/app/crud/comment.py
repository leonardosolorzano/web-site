"""
Funciones CRUD para el modelo Comment.
"""

from sqlalchemy.orm import Session

from app.models.comment import Comment
from app.models.post import Post
from app.models.user import User
from app.schemas.comment import CommentCreate


def get_comment_by_id(db: Session, comment_id: int) -> Comment | None:
    return db.query(Comment).filter(Comment.id == comment_id).first()


def get_comments_by_post(db: Session, post_id: int) -> list[Comment]:
    """Lista todos los comentarios de un post, del más viejo al más nuevo."""
    return (
        db.query(Comment)
        .filter(Comment.post_id == post_id)
        .order_by(Comment.created_at.asc())
        .all()
    )


def create_comment(
    db: Session, comment_in: CommentCreate, post: Post, author: User
) -> Comment:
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
    db.delete(db_comment)
    db.commit()
