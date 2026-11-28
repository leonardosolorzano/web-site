"""
Este módulo configura la conexión a la base de datos usando SQLAlchemy.

Conceptos clave de SQLAlchemy que usamos aquí:
  - Engine: el objeto que sabe CÓMO conectarse a la base de datos
    (qué driver usar, en qué dirección, etc). Se crea UNA sola vez.
  - SessionLocal: una "fábrica" de sesiones. Cada request HTTP va a pedir
    su propia sesión para hacer consultas, y la cierra al terminar.
  - Base: la clase de la que van a heredar todos nuestros modelos (tablas).
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings

# connect_args solo es necesario para SQLite: por defecto SQLite no permite
# que el mismo objeto de conexión sea usado por varios threads a la vez,
# pero FastAPI puede manejar requests en distintos threads, así que lo
# desactivamos. Si usaras PostgreSQL/MySQL, este diccionario iría vacío.
connect_args = (
    {"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}
)

# El "engine" es el punto central de conexión a la base de datos.
# echo=False evita que SQLAlchemy imprima cada consulta SQL en consola
# (podés ponerlo en True temporalmente para debuguear consultas).
engine = create_engine(settings.DATABASE_URL, connect_args=connect_args, echo=False)

# sessionmaker crea una "clase fábrica" de sesiones.
# - autocommit=False: nosotros decidimos explícitamente cuándo guardar (commit).
# - autoflush=False: SQLAlchemy no envía cambios pendientes a la DB automáticamente
#   antes de cada consulta; lo controlamos nosotros para más previsibilidad.
# - bind=engine: le decimos con qué motor de base de datos debe trabajar.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base es la clase padre de la que heredarán todos nuestros modelos (User, Post, Comment).
# SQLAlchemy usa esta clase para saber qué tablas existen y poder crearlas.
Base = declarative_base()


def get_db():
    """
    Esta función es una "dependencia" de FastAPI (se usa con Depends(get_db)).

    Es un generador: crea una sesión nueva, la entrega (yield) para que la
    ruta la use, y cuando la ruta termina (sin importar si hubo error o no),
    el bloque "finally" se ejecuta y cierra la sesión.

    Esto garantiza que NUNCA se queden conexiones abiertas "colgadas".
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
