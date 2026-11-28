"""
Punto de entrada principal de la aplicación FastAPI.

Este es el archivo que uvicorn ejecuta para levantar el servidor:
  uv run uvicorn app.main:app --reload
                    ^^^^^^^^^^^^^^^ módulo:variable -> app/main.py, variable "app"
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Importar app.models ejecuta app/models/__init__.py, que a su vez importa
# User, Post y Comment. Esto es necesario para que Base.metadata "conozca"
# todas las tablas antes de llamar a create_all().
import app.models  # noqa: F401
from app.api.routes import auth, comments, posts, users
from app.core.config import settings
from app.db.database import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    "lifespan" es la forma moderna de FastAPI de ejecutar código al INICIAR
    y al APAGAR la aplicación (reemplaza a los antiguos eventos startup/shutdown).

    Todo lo que está ANTES del "yield" corre al arrancar el servidor.
    Todo lo que está DESPUÉS del "yield" corre al apagarlo.
    """
    # Crea automáticamente todas las tablas que no existan aún en la base
    # de datos, según los modelos definidos (User, Post, Comment).
    # NOTA: para proyectos reales en producción, lo ideal es usar Alembic
    # (migraciones versionadas) en vez de create_all, que no sabe manejar
    # cambios en tablas ya existentes.
    Base.metadata.create_all(bind=engine)
    yield
    # (Acá podrías cerrar conexiones externas, por ejemplo, si las hubiera)


# Instancia principal de la aplicación. FastAPI usa estos metadatos
# para generar automáticamente la documentación interactiva en /docs.
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="API REST para un blog: usuarios, posts y comentarios.",
    version="0.1.0",
    lifespan=lifespan,
)

# Middleware de CORS (Cross-Origin Resource Sharing).
# Sin esto, un frontend corriendo en, por ejemplo, http://localhost:5173
# sería BLOQUEADO por el navegador al intentar llamar a esta API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,  # Qué dominios pueden llamar a la API.
    allow_credentials=True,       # Permite enviar cookies/headers de autenticación.
    allow_methods=["*"],          # Permite todos los métodos HTTP (GET, POST, etc).
    allow_headers=["*"],          # Permite todos los headers personalizados.
)

# Montamos cada router bajo el prefijo común "/api".
# Por ejemplo, el router de "auth" (prefix="/auth") termina quedando en "/api/auth".
app.include_router(auth.router, prefix="/api")
app.include_router(users.router, prefix="/api")
app.include_router(posts.router, prefix="/api")
app.include_router(comments.router, prefix="/api")


@app.get("/", tags=["Salud"])
def health_check():
    """
    Endpoint simple para verificar que el servidor está vivo.
    Útil para monitoreo, balanceadores de carga, o simplemente probar
    que todo arrancó bien al entrar a http://localhost:8000/
    """
    return {"status": "ok", "project": settings.PROJECT_NAME}
