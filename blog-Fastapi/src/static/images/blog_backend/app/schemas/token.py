"""
Schema de la respuesta que se devuelve al hacer login exitosamente.
"""

from pydantic import BaseModel


class Token(BaseModel):
    # El token JWT en sí, como string.
    access_token: str
    # OAuth2 exige indicar el "tipo" de token; casi siempre es "bearer",
    # lo que significa que el cliente debe enviarlo como:
    # Authorization: Bearer <token>
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    """
    Representa el contenido (payload) que esperamos encontrar DENTRO
    de un token JWT ya decodificado. "sub" es el estándar JWT para
    identificar al dueño del token (en nuestro caso, el email del usuario).
    """

    sub: str | None = None
