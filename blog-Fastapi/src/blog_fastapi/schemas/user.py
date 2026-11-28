"""
Schemas (modelos de validación) de Pydantic para el recurso Usuario.

¿Por qué hay varios schemas para "lo mismo"?
  - UserBase:   campos comunes.
  - UserCreate: lo que el cliente ENVÍA al registrarse (incluye password).
  - UserUpdate: lo que el cliente puede actualizar (todo opcional).
  - UserOut:    lo que la API DEVUELVE. NUNCA incluye la contraseña
                (ni siquiera el hash), para no filtrar información sensible.
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserBase(BaseModel):
    # EmailStr valida automáticamente el formato del email.
    email: EmailStr
    full_name: str = Field(min_length=1, max_length=150)


class UserCreate(UserBase):
    """Datos requeridos para registrar un usuario nuevo."""

    # min_length=8 es una validación básica de seguridad para la contraseña.
    password: str = Field(min_length=8, max_length=128)


class UserUpdate(BaseModel):
    """
    Datos que un usuario puede actualizar de su propio perfil.
    Todos los campos son opcionales: el cliente solo envía lo que quiere cambiar.
    """

    full_name: str | None = Field(default=None, min_length=1, max_length=150)
    password: str | None = Field(default=None, min_length=8, max_length=128)


class UserOut(UserBase):
    """Lo que la API devuelve al consultar un usuario."""

    id: int
    is_active: bool
    is_superuser: bool
    created_at: datetime

    # from_attributes=True permite construir este schema a partir de un objeto
    # SQLAlchemy (que expone atributos, no un dict). Sin esto, el
    # response_model de FastAPI fallaría al serializar "user" de la base.
    model_config = ConfigDict(from_attributes=True)
