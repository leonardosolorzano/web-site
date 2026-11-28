"""
Dependencias de la capa WEB (páginas HTML).

La web autentica a los usuarios con una cookie HttpOnly llamada
"access_token" (se setea al hacer login). Estas dependencias leen esa
cookie, validan el JWT y devuelven el usuario actual.

Versiones:
  - get_optional_current_user: devuelve el User, o None si no hay sesión
    (para que las páginas públicas muestren "login" o "logout" según el caso).
  - require_current_user: exige sesión activa. Si no la hay, lanza
    LoginRequiredError (que main.py convierte en redirección a /login).
"""

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from blog_fastapi.core.security import decode_access_token
from blog_fastapi.crud.user import get_user_by_email
from blog_fastapi.database import get_db
from blog_fastapi.models.user import User

# Nombre de la cookie donde guardamos el JWT de sesión de la web.
ACCESS_TOKEN_COOKIE = "access_token"


class LoginRequiredError(Exception):
    """Excepción personalizada que indica que la sesión está requerida."""

    def __init__(self, redirect_to: str = "/login"):
        self.redirect_to = redirect_to


def get_optional_current_user(
    request: Request,
    db: Session = Depends(get_db),
) -> User | None:
    """Devuelve el usuario autenticado por cookie (o None si no hay sesión)."""
    token = request.cookies.get(ACCESS_TOKEN_COOKIE)
    if not token:
        return None

    email = decode_access_token(token)
    if email is None:
        return None

    return get_user_by_email(db, email=email)


def require_current_user(
    request: Request,
    current_user: User | None = Depends(get_optional_current_user),
) -> User:
    """
    Exige sesión activa en páginas web.

    Si no hay sesión, lanza LoginRequiredError. Un handler registrado en
    main.py la convierte en una redirección 303 a la página de login.
    La URL original se guarda como "next" para volver después de autenticarse.
    """
    if current_user is None:
        raise LoginRequiredError(redirect_to=f"/login?next={request.url.path}")
    return current_user
