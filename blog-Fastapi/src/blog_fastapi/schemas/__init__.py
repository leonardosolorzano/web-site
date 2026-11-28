"""Paquete de schemas de Pydantic. Importamos los más usados para comodidad."""

from blog_fastapi.schemas.comment import CommentBase, CommentCreate, CommentOut  # noqa: F401
from blog_fastapi.schemas.post import (  # noqa: F401
    PostBase,
    PostCreate,
    PostListOut,
    PostOut,
    PostUpdate,
)
from blog_fastapi.schemas.token import Token, TokenPayload  # noqa: F401
from blog_fastapi.schemas.user import (  # noqa: F401
    UserBase,
    UserCreate,
    UserOut,
    UserUpdate,
)
