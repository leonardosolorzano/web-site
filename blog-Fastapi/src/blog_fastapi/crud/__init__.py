"""Paquete CRUD: funciones de acceso a datos por recurso."""

from blog_fastapi.crud.comment import (  # noqa: F401
    create_comment,
    delete_comment,
    get_comment_by_id,
    get_comments_by_post,
)
from blog_fastapi.crud.post import (  # noqa: F401
    create_post,
    count_posts,
    delete_post,
    get_post_by_id,
    get_post_by_slug,
    get_posts,
    update_post,
)
from blog_fastapi.crud.user import (  # noqa: F401
    authenticate_user,
    create_user,
    get_user_by_email,
    get_user_by_id,
    update_user,
)
