"""
Funciones CRUD (Create, Read, Update, Delete) para el modelo User.

Todas reciben "db: Session" (la sesión de SQLAlchemy) como primer parámetro,
en vez de crearla ellas mismas. Esto se llama "inyección de dependencias" y
permite que estas funciones se puedan testear fácilmente pasando una sesión falsa.
"""

from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


def get_user_by_id(db: Session, user_id: int) -> User | None:
    """Busca un usuario por su id. Devuelve None si no existe."""
    # .query(User) arma una consulta SQL tipo "SELECT * FROM users".
    # .filter(...) agrega el "WHERE id = user_id".
    # .first() ejecuta la consulta y devuelve la primera fila (o None).
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> User | None:
    """Busca un usuario por su email (usado al hacer login)."""
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, user_in: UserCreate) -> User:
    """
    Crea un usuario nuevo en la base de datos.
    "user_in" es el schema Pydantic validado que llegó desde la API.
    """
    # Nunca guardamos la contraseña en texto plano: la hasheamos primero.
    db_user = User(
        email=user_in.email,
        full_name=user_in.full_name,
        hashed_password=hash_password(user_in.password),
    )
    # add() marca el objeto para ser insertado en la próxima transacción.
    db.add(db_user)
    # commit() ejecuta realmente el INSERT en la base de datos.
    db.commit()
    # refresh() vuelve a leer el objeto desde la DB, para traer campos
    # generados automáticamente como el "id" o "created_at".
    db.refresh(db_user)
    return db_user


def update_user(db: Session, db_user: User, user_in: UserUpdate) -> User:
    """Actualiza los campos de un usuario existente con datos parciales."""
    # model_dump(exclude_unset=True) devuelve SOLO los campos que el
    # cliente realmente envió (ignora los que quedaron como None por defecto).
    update_data = user_in.model_dump(exclude_unset=True)

    # Si viene una contraseña nueva, la hasheamos antes de guardarla.
    if "password" in update_data:
        update_data["hashed_password"] = hash_password(update_data.pop("password"))

    # setattr actualiza dinámicamente cada atributo del objeto SQLAlchemy.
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
    Devuelve None si algo falla (por seguridad, no decimos CUÁL de los dos falló).
    """
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user
