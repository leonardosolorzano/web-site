"""Paquete de la capa web: pages HTML server-rendered."""

from blog_fastapi.web.deps import (  # noqa: F401
    ACCESS_TOKEN_COOKIE,
    get_optional_current_user,
    require_current_user,
)
