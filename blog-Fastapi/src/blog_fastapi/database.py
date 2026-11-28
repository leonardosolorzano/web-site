"""
Capa de acceso a la base de datos con SQLAlchemy.

Conceptos clave:
  - Engine: sabe CÓMO conectarse a la base de datos (driver, dirección, etc.).
    Se crea UNA sola vez y se reutiliza en toda la app.
  - SessionLocal: una "fábrica" de sesiones. Cada request pide su propia
    sesión (get_db) y la cierra al terminar, garantizando que no queden
    conexiones abiertas "colgadas".
  - Base: la clase de la que heredan todos nuestros modelos (tablas).
"""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from blog_fastapi.config import settings

# Los parámetros de conexión son distintos según el motor de base de datos.
# SQLite no permite usar la misma conexión desde varios threads a la vez,
# y FastAPI puede atender requests en threads distintos, así que hay que
# desactivar ese chequeo. Con PostgreSQL/MySQL este dict va vacío.
connect_args = {"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}

# echo=False evita que SQLAlchemy imprima cada consulta SQL en consola.
# Podés ponerlo en True temporalmente para debuggear consultas.
engine = create_engine(settings.DATABASE_URL, connect_args=connect_args, echo=False)

# sessionmaker devuelve una "clase" (SessionLocal) que instancia sesiones:
#   - autocommit=False: nosotros decidimos cuándo guardar (commit).
#   - autoflush=False: no envía cambios pendientes solos; controlamos nosotros.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """Clase base de la que heredan todos los modelos (User, Post, Comment)."""


def get_db() -> Generator[Session]:
    """
    Dependencia de FastAPI para obtener una sesión de base de datos.

    Es un generador: crea la sesión, la entrega con yield para que la ruta
    la use, y cuando la ruta termina (haya error o no) el finally la cierra.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
