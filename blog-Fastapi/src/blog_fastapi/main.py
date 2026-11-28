"""
Punto de entrada principal de la aplicación.

Se ejecuta con el comando (desde la raíz del proyecto):
  uv run blog-fastapi                 # usa la función run() de abajo
  # o directamente:
  uv run uvicorn blog_fastapi.main:app --reload

Dividir "api" (JSON) de "web" (HTML) mantiene la app organizada:
  - /api/*   -> API REST para consumir desde frontends/móviles (/docs la documenta).
  - /        -> páginas HTML server-rendered (home, posts, login, perfil, ...).
"""

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request, status
from fastapi.exception_handlers import http_exception_handler
from fastapi.exceptions import HTTPException as FastAPIHTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

# Importar blog_fastapi.models ejecuta models/__init__.py, que registra todas
# las tablas en Base.metadata ANTES de llamar a create_all() en el lifespan.
import blog_fastapi.models  # noqa: F401
from blog_fastapi.api.routes import api_router
from blog_fastapi.config import settings
from blog_fastapi.database import Base, engine
from blog_fastapi.templates import templates
from blog_fastapi.web.routes import router as web_router
from blog_fastapi.web.deps import LoginRequiredError

# Rutas absolutas a los recursos estáticos/templates (no dependen del CWD).
STATIC_DIR = Path(__file__).resolve().parent.parent / "static"
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Código que corre al INICIAR y al APAGAR la aplicación.

    - Antes del yield: al arrancar. Aquí creamos las tablas que falten.
    - Después del yield: al apagar (acá se podrían cerrar conexiones, etc.).

    NOTA: create_all() crea tablas nuevas pero NO migra las existentes.
    Para producción conviene usar Alembic (migraciones versionadas).
    """
    Base.metadata.create_all(bind=engine)
    yield


# Instancia principal. FastAPI usa estos metadatos para generar /docs.
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Blog completo: API REST (JWT) + frontend server-rendered con FastAPI.",
    version=settings.VERSION,
    lifespan=lifespan,
)

# Middleware CORS: sin esto, un frontend en otro origen (ej: Vite en :5173)
# sería bloqueado por el navegador al intentar llamar a esta API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Archivos estáticos: /static/... -> src/static (css, js, imágenes).
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# Routers: la API bajo /api, y las páginas web en la raíz.
app.include_router(api_router, prefix="/api")
app.include_router(web_router)


@app.exception_handler(FastAPIHTTPException)
async def http_exception_handler_page(request: Request, exc: FastAPIHTTPException):
    """
    Manejador global de errores.

    - Para rutas /api/*: devuelve el JSON estándar de FastAPI.
    - Para las páginas web: renderiza error.html con una vista amigable.
    """
    if request.url.path.startswith("/api/"):
        return await http_exception_handler(request, exc)

    heading = (
        "Page not found" if exc.status_code == status.HTTP_404_NOT_FOUND else "Something went wrong"
    )
    detail = exc.detail if isinstance(exc.detail, str) else "We could not complete your request."
    return templates.TemplateResponse(
        request=request,
        name="error.html",
        context={
            "status_code": exc.status_code,
            "heading": heading,
            "detail": detail,
            "current_user": None,
        },
        status_code=exc.status_code,
    )


@app.exception_handler(LoginRequiredError)
async def login_required_handler(request: Request, exc: LoginRequiredError):
    """
    Convierte LoginRequiredError (lanzada por dependencias web) en una
    redirección 303 a la página de login.
    """
    return RedirectResponse(exc.redirect_to, status_code=303)


def run() -> None:
    """
    Función de inicio para el comando "blog-fastapi".
    Usa host/puerto/reload configurables desde el .env (ver Settings).
    """
    import uvicorn

    uvicorn.run(
        "blog_fastapi.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
    )


if __name__ == "__main__":
    run()
