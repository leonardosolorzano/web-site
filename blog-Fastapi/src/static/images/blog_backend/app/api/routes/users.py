"""
Endpoints relacionados al usuario autenticado (su propio perfil).
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_active_user
from app.crud.user import update_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserOut, UserUpdate

router = APIRouter(prefix="/users", tags=["Usuarios"])


@router.get("/me", response_model=UserOut)
def read_my_profile(current_user: User = Depends(get_current_active_user)):
    """
    Devuelve el perfil del usuario actualmente autenticado.

    Depends(get_current_active_user) hace todo el trabajo pesado:
    lee el header Authorization, valida el JWT, y nos entrega el objeto
    User ya cargado desde la base de datos. Si el token no es válido,
    esta dependencia lanza un 401 ANTES de que el código de la ruta corra.
    """
    return current_user


@router.patch("/me", response_model=UserOut)
def update_my_profile(
    user_in: UserUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """
    Actualiza el perfil del usuario autenticado.
    PATCH (a diferencia de PUT) implica una actualización PARCIAL:
    el cliente solo manda los campos que quiere cambiar.
    """
    updated_user = update_user(db, db_user=current_user, user_in=user_in)
    return updated_user
