"""
Este módulo define "dependencias" reutilizables de FastAPI.

Una dependencia es una función que FastAPI ejecuta automáticamente ANTES
de correr el código de una ruta, y cuyo resultado se "inyecta" como
parámetro de esa ruta. Es el mecanismo central de FastAPI para reutilizar
lógica común (como "obtener la sesión de DB" o "verificar quién es el usuario").
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.core.config import settings
from app.crud.user import get_user_by_email
from app.db.database import get_db
from app.models.user import User
from app.schemas.token import TokenPayload

# OAuth2PasswordBearer le dice a FastAPI (y a la documentación /docs) CÓMO
# se espera recibir el token: como header "Authorization: Bearer <token>".
# tokenUrl apunta al endpoint donde el cliente puede obtener el token
# (se usa solo para que /docs muestre el botón "Authorize" correctamente).
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme),
) -> User:
    """
    Dependencia que:
      1. Toma el token JWT enviado por el cliente (gracias a oauth2_scheme).
      2. Lo decodifica y valida la firma con nuestra SECRET_KEY.
      3. Busca en la base de datos al usuario indicado en el token.
      4. Si algo falla en cualquier paso, lanza un error 401 (No autorizado).

    Cualquier ruta que necesite "saber quién está logueado" simplemente
    agrega el parámetro: current_user: User = Depends(get_current_user)
    """
    # Excepción reutilizable para cualquier fallo de autenticación.
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudieron validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        # jwt.decode verifica la firma del token Y que no haya expirado.
        # Si el token fue alterado o expiró, lanza JWTError automáticamente.
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        # Extraemos el "sub" (subject) del payload: en nuestro caso, el email.
        email: str | None = payload.get("sub")
        if email is None:
            raise credentials_exception
        token_data = TokenPayload(sub=email)
    except JWTError:
        # Token inválido, mal formado, o firma incorrecta.
        raise credentials_exception

    # Buscamos al usuario real en la base de datos.
    user = get_user_by_email(db, email=token_data.sub)
    if user is None:
        raise credentials_exception

    return user


def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Dependencia adicional que, además de identificar al usuario,
    verifica que su cuenta esté activa (is_active=True).
    Útil para "banear" usuarios sin borrar sus datos.
    """
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Usuario inactivo")
    return current_user
