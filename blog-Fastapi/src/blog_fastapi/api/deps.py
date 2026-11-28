"""
Dependencias reutilizables de FastAPI.

Una dependencia es una función que FastAPI ejecuta ANTES del código de una
ruta y cuyo resultado se inyecta como parámetro. Es el mecanismo central
para reutilizar lógica común ("inyectar la sesión de DB" o "saber quién es
el usuario actual").
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from blog_fastapi.crud.user import get_user_by_email
from blog_fastapi.database import get_db
from blog_fastapi.models.user import User

# OAuth2PasswordBearer le dice a FastAPI (y a la documentación /docs) que el
# token llega como header "Authorization: Bearer <token>".
# tokenUrl apunta al endpoint donde el cliente obtiene el token.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme),
) -> User:
    """
    Identifica al usuario autenticado a partir del token del header.

    1. Toma el token JWT del header Authorization.
    2. Lo valida y extrae el email ("sub").
    3. Busca el usuario en la base de datos.
    4. Si algo falla, responde 401 (No autorizado).
    """
    from blog_fastapi.core.security import decode_access_token

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    email = decode_access_token(token)
    if email is None:
        raise credentials_exception

    user = get_user_by_email(db, email=email)
    if user is None:
        raise credentials_exception

    return user


def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    """Además de identificar al usuario, verifica que su cuenta esté activa."""
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user
