"""
Endpoints de la API REST para las rutas HTTP.

Separamos la "capa web" (páginas HTML en blog_fastapi.web) de la "capa API"
(JSON, pensada para consumirse desde frontends o aplicaciones móviles).
"""

from fastapi import APIRouter

from blog_fastapi.api.routes import auth, comments, posts, users

# Router "macro" que agrupa todos los sub-routers. Se monta en main.py
# bajo el prefijo "/api": por ejemplo, "/api/auth/login".
api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(posts.router)
api_router.include_router(comments.router)
