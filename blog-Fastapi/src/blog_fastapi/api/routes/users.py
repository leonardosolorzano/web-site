"""
Endpoints de la API REST para el recurso Usuario (el propio perfil autenticado).
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from blog_fastapi.api.deps import get_current_active_user
from blog_fastapi.crud.user import update_user
from blog_fastapi.database import get_db
from blog_fastapi.models.user import User
from blog_fastapi.schemas.user import UserOut, UserUpdate

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserOut)
def read_my_profile(current_user: User = Depends(get_current_active_user)):
    """
    Devuelve el perfil del usuario autenticado.

    Depends(get_current_active_user) hace todo el trabajo: lee el header
    Authorization, valida el JWT y entrega el objeto User ya cargado desde
    la base de datos. Si el token no es válido, responde 401 antes de correr.
    """
    return current_user


@router.put("/me", response_model=UserOut)
def update_my_profile(
    user_in: UserUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """
    Actualiza el perfil del usuario autenticado (nombre y/o contraseña).
    PUT: reemplaza los campos enviados; los no enviados quedan igual.
    """
    return update_user(db, db_user=current_user, user_in=user_in)
