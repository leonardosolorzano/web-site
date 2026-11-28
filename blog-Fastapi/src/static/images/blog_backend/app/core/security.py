"""
Este módulo agrupa TODO lo relacionado a seguridad:
  - Cómo convertimos una contraseña en texto plano en un "hash" seguro.
  - Cómo verificamos que una contraseña coincide con su hash.
  - Cómo creamos un token JWT (JSON Web Token) para autenticar usuarios.

Nunca guardamos contraseñas en texto plano en la base de datos. Guardamos
un "hash" (una huella digital irreversible) generado con bcrypt.
"""

# datetime y timedelta se usan para calcular cuándo expira un token.
from datetime import datetime, timedelta, timezone

# jwt (de python-jose) nos permite crear y decodificar tokens JWT firmados.
from jose import jwt

# CryptContext (de passlib) maneja el hasheo y verificación de contraseñas
# de forma segura, usando el algoritmo bcrypt (resistente a ataques de fuerza bruta).
from passlib.context import CryptContext

from app.core.config import settings

# Creamos un "contexto" de hasheo indicando qué esquema usar (bcrypt).
# passlib se encarga de todos los detalles (salt, rondas de cómputo, etc.)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """
    Recibe una contraseña en texto plano y devuelve su hash bcrypt.
    Este hash es lo único que se guarda en la base de datos.
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Compara una contraseña en texto plano (la que el usuario escribió al
    hacer login) contra el hash guardado en la base de datos.
    Devuelve True si coinciden, False si no.
    """
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(subject: str, expires_delta: timedelta | None = None) -> str:
    """
    Crea un JWT (token de acceso) para un usuario.

    Parámetros:
      - subject: normalmente el identificador único del usuario (ej: su email o id).
        Se guarda dentro del token en el campo estándar "sub" (subject).
      - expires_delta: cuánto tiempo debe durar el token. Si no se indica,
        usamos el valor configurado en settings.ACCESS_TOKEN_EXPIRE_MINUTES.

    Un JWT tiene 3 partes: header.payload.signature
      - El "payload" contiene datos como el "sub" y la fecha de expiración "exp".
      - La "signature" se genera con SECRET_KEY, así el servidor puede detectar
        si alguien intentó modificar el token.
    """
    # Calculamos el momento exacto en que el token dejará de ser válido.
    if expires_delta is not None:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )

    # "to_encode" es el contenido (payload) que irá dentro del token.
    # "sub" es el estándar JWT para indicar "de quién es este token".
    # "exp" es el estándar JWT para la fecha de expiración.
    to_encode = {"sub": subject, "exp": expire}

    # jwt.encode firma el payload usando nuestra SECRET_KEY y el algoritmo
    # configurado (HS256 por defecto), devolviendo el token como string.
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt
