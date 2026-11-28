"""
Módulo de seguridad: hash de contraseñas y creación/validación de JWT.

¿Por qué hashear contraseñas? Nunca guardamos la contraseña en texto plano.
Guardamos un "hash" (una huella digital irreversible) generado con bcrypt
porque, si la base de datos se filtra, las contraseñas no quedan expuestas.

¿Por qué JWT? Es autenticación "stateless": el servidor no guarda sesiones;
cada request se autentica firmando un token que solo el servidor puede
validar (usa SECRET_KEY).
"""

from datetime import UTC, datetime, timedelta
from typing import Any

from jose import JWTError, jwt
from passlib.context import CryptContext

from blog_fastapi.config import settings

# CryptContext de passlib maneja el hasheo/verificación de forma segura usando
# bcrypt. "deprecated='auto'" permite ir migrando a esquemas más nuevos.
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Recibe una contraseña en texto plano y devuelve su hash bcrypt."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Compara una contraseña en texto plano contra el hash guardado."""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(subject: str, expires_delta: timedelta | None = None) -> str:
    """
    Crea un JWT de acceso para un usuario.

    subject: el identificador del usuario (usamos su email) que viaja en el
    campo estándar "sub" del token.
    expires_delta: duración del token. Si no se indica, usamos lo configurado
    en settings.ACCESS_TOKEN_EXPIRE_MINUTES.
    """
    if expires_delta is not None:
        expire = datetime.now(UTC) + expires_delta
    else:
        expire = datetime.now(UTC) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    # Payload con los estándares JWT "sub" (dueño del token) y "exp" (expiración).
    to_encode: dict[str, Any] = {"sub": subject, "exp": expire}

    # jwt.encode firma el payload con nuestra SECRET_KEY y el algoritmo
    # configurado, devolviendo el token como string.
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> str | None:
    """
    Valida un JWT y devuelve el "sub" (email del usuario).
    Devuelve None si el token es inválido, fue alterado o expiró.
    La usan tanto la API (header Authorization) como la web (cookie).
    """
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        sub: str | None = payload.get("sub")
        return sub
    except JWTError:
        # Cualquier error (firma inválida, token expirado) => token no válido.
        return None
