"""
Funciones CRUD (Create, Read, Update, Delete) para el modelo User.

Todas reciben "db: Session" como primer parámetro en vez de crearla ellas
mismas (inyección de dependencias). Así son fáciles de testear pasando
una sesión de prueba.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from blog_fastapi.core.security import hash_password, verify_password
from blog_fastapi.models.user import User
from blog_fastapi.schemas.user import UserCreate, UserUpdate


def get_user_by_id(db: Session, user_id: int) -> User | None:
    """Busca un usuario por su id. Devuelve None si no existe."""
    return db.scalars(select(User).where(User.id == user_id)).first()


def get_user_by_email(db: Session, email: str) -> User | None:
    """Busca un usuario por su email (usado para login y registro)."""
    return db.scalars(select(User).where(User.email == email)).first()


def create_user(db: Session, user_in: UserCreate) -> User:
    """
    Crea un usuario nuevo.
    Nunca guardamos la contraseña en texto plano: la hasheamos primero.
    """
    db_user = User(
        email=user_in.email,
        full_name=user_in.full_name,
        hashed_password=hash_password(user_in.password),
    )
    db.add(db_user)  # Marca el objeto para insertarlo.
    db.commit()  # Ejecuta el INSERT real.
    db.refresh(db_user)  # Recarga campos generados (id, created_at).
    return db_user


def update_user(db: Session, db_user: User, user_in: UserUpdate) -> User:
    """Actualiza los campos de un usuario existente con datos parciales."""
    # model_dump(exclude_unset=True) devuelve SOLO los campos que el cliente
    # envió realmente (ignora los que quedaron en None por defecto).
    update_data = user_in.model_dump(exclude_unset=True)

    # Si llega una contraseña nueva, la hasheamos antes de guardarla.
    if "password" in update_data:
        update_data["hashed_password"] = hash_password(update_data.pop("password"))

    # setattr actualiza cada atributo del objeto SQLAlchemy dinámicamente.
    for field, value in update_data.items():
        setattr(db_user, field, value)

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    """
    Verifica las credenciales de login.
    Devuelve el usuario si el email existe Y la contraseña es correcta.
    Devuelve None si algo falla (por seguridad, no decimos QUÉ falló).
    """
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user
