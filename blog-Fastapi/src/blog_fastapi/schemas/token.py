"""
Schemas relacionados con la autenticación (tokens JWT).
"""

from pydantic import BaseModel


class Token(BaseModel):
    """Respuesta de un login exitoso."""

    # El token JWT en sí, como string.
    access_token: str
    # OAuth2 exige indicar el "tipo"; casi siempre "bearer" (el cliente lo
    # envía como: Authorization: Bearer <token>).
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    """
    Contenido (payload) que esperamos encontrar DENTRO de un JWT ya decodificado.
    "sub" es el estándar JWT para identificar al dueño del token
    (en nuestro caso, el email del usuario).
    """

    sub: str | None = None
