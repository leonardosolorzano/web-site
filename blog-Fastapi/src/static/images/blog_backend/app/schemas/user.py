"""
Schemas (esquemas) de Pydantic para el recurso Usuario.

¿Por qué tener varios schemas distintos para "lo mismo"?
  - UserBase: campos comunes compartidos entre varios schemas.
  - UserCreate: lo que el CLIENTE envía al registrarse (incluye password).
  - UserUpdate: lo que el cliente puede enviar para actualizar su perfil
    (todos los campos opcionales, porque puede querer cambiar solo uno).
  - UserOut: lo que la API DEVUELVE al cliente (NUNCA incluye la contraseña,
    ni siquiera el hash, para no filtrar información sensible).
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserBase(BaseModel):
    # EmailStr valida automáticamente que el string tenga formato de email válido.
    email: EmailStr
    full_name: str = Field(min_length=1, max_length=150)


class UserCreate(UserBase):
    """Datos requeridos para registrar un usuario nuevo."""

    # min_length=8 es una validación básica de seguridad para la contraseña.
    password: str = Field(min_length=8, max_length=128)


class UserUpdate(BaseModel):
    """
    Datos que un usuario puede actualizar de su propio perfil.
    Todos los campos son opcionales (por eso "| None = None"): el cliente
    solo envía los campos que quiere cambiar.
    """

    full_name: str | None = Field(default=None, min_length=1, max_length=150)
    password: str | None = Field(default=None, min_length=8, max_length=128)


class UserOut(UserBase):
    """Lo que la API devuelve al cliente al consultar un usuario."""

    id: int
    is_active: bool
    created_at: datetime

    # model_config con from_attributes=True le dice a Pydantic que puede
    # construir este schema a partir de un objeto SQLAlchemy (que usa
    # atributos, no un diccionario). Sin esto, "UserOut.model_validate(user_db)"
    # fallaría porque Pydantic por defecto espera un dict.
    model_config = ConfigDict(from_attributes=True)
