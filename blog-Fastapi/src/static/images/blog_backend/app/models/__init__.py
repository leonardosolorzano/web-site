# Marca la carpeta "models" como paquete de Python.
# Importamos aquí todos los modelos para que, al hacer "from app.db.database import Base"
# en otro lugar y luego "Base.metadata.create_all()", SQLAlchemy YA conozca
# todas las tablas (User, Post, Comment) y pueda crearlas correctamente.
from app.models.user import User          # noqa: F401  (se importa aunque no se use aquí)
from app.models.post import Post          # noqa: F401
from app.models.comment import Comment    # noqa: F401
