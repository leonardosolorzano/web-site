"""
Rutas de la capa WEB: páginas HTML del blog (frontend server-rendered).

Estas rutas renderizan templates con Jinja2 y forman la interfaz pública del
blog: home, detalle de posts, login/registro, perfil, etc.

Autenticación: usamos una cookie HttpOnly ("access_token") que contiene el
mismo JWT que la API REST. Así, el navegador se autentica automáticamente y
no necesitamos guardar tokens en localStorage (más seguro contra XSS).
"""

from fastapi import APIRouter, Depends, Form, HTTPException, Request, Response, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from blog_fastapi.config import settings
from blog_fastapi.crud.comment import (
    create_comment,
    delete_comment,
    get_comment_by_id,
    get_comments_by_post,
)
from blog_fastapi.crud.post import (
    create_post,
    delete_post,
    get_post_by_slug,
    update_post,
)
from blog_fastapi.crud.user import (
    authenticate_user,
    create_user,
    get_user_by_email,
    get_user_by_id,
    update_user,
)
from blog_fastapi.database import get_db
from blog_fastapi.models.post import Post
from blog_fastapi.models.user import User
from blog_fastapi.schemas.comment import CommentCreate
from blog_fastapi.schemas.post import PostCreate, PostUpdate
from blog_fastapi.schemas.user import UserCreate, UserUpdate
from blog_fastapi.services.web import (
    comment_to_dict,
    format_datetime,
    get_home_page,
    get_user_posts_page,
    post_to_dict,
)
from blog_fastapi.services.permissions import can_manage_comment, can_manage_post
from blog_fastapi.templates import templates
from blog_fastapi.web.deps import (
    ACCESS_TOKEN_COOKIE,
    get_optional_current_user,
    require_current_user,
)

router = APIRouter(tags=["Web pages"], include_in_schema=False)


# ---------------------------------------------------------------------------
# Helpers internos
# ---------------------------------------------------------------------------
def _render(request: Request, name: str, context: dict, status_code: int = 200) -> Response:
    """Renderiza un template asegurando que "request" siempre esté en el contexto."""
    return templates.TemplateResponse(
        request=request, name=name, context=context, status_code=status_code
    )


def _safe_next(next_url: str | None) -> str:
    """
    Valida el parámetro "next" para redirecciones (evita open-redirect).
    Solo permite rutas internas: que empiecen con "/" pero no con "//".
    """
    if next_url and next_url.startswith("/") and not next_url.startswith("//"):
        return next_url
    return "/"


def _validation_error_detail(exc: Exception, default: str) -> str:
    """
    Extrae un mensaje legible de un error de validación de Pydantic
    (la excepción se lanza al crear un schema con datos inválidos).
    """
    errors = exc.errors()
    if not errors:
        return default
    return errors[0].get("msg", default)


def _get_post_or_404(db: Session, slug: str, *, published_only: bool = True) -> Post:
    """Busca un post y lanza 404 si no existe (o si no está publicado)."""
    post = get_post_by_slug(db, slug=slug)
    if post is None or (published_only and not post.is_published):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return post


def _base_context(request: Request, current_user: User | None) -> dict:
    """Contexto común para todas las páginas (útil para el navbar)."""
    return {"request": request, "current_user": current_user}


# ---------------------------------------------------------------------------
# Páginas públicas
# ---------------------------------------------------------------------------
@router.get("/", name="home")
def home(
    request: Request,
    current_user: User | None = Depends(get_optional_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Portada: lista los posts publicados, con paginación "load more"."""
    page = get_home_page(db, skip=0, limit=5, current_user=current_user)
    return _render(
        request,
        "home.html",
        {**_base_context(request, current_user), **page},
    )


@router.get("/posts/{slug}", name="post")
def post_detail(
    slug: str,
    request: Request,
    current_user: User | None = Depends(get_optional_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Detalle de un post: contenido completo + comentarios."""
    post = _get_post_or_404(db, slug)
    comments = get_comments_by_post(db, post_id=post.id)
    return _render(
        request,
        "post.html",
        {
            **_base_context(request, current_user),
            "post": post_to_dict(post, current_user),
            "comments": [comment_to_dict(c, current_user) for c in comments],
        },
    )


@router.get("/about", name="about")
def about(
    request: Request,
    current_user: User | None = Depends(get_optional_current_user),
) -> Response:
    """Página estática «Acerca de»."""
    return _render(request, "about.html", _base_context(request, current_user))


@router.get("/users/{user_id}", name="public_profile")
def public_profile(
    user_id: int,
    request: Request,
    current_user: User | None = Depends(get_optional_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Perfil público de un usuario: datos + sus posts publicados."""
    user = get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    page = get_user_posts_page(db, author_id=user.id)
    return _render(
        request,
        "public_profile.html",
        {
            **_base_context(request, current_user),
            "profile_user": {
                "id": user.id,
                "full_name": user.full_name,
                "email": user.email,
                "created_at": format_datetime(user.created_at),
            },
            **page,
        },
    )


# ---------------------------------------------------------------------------
# Autenticación web (login / registro / logout)
# ---------------------------------------------------------------------------
@router.get("/login", name="login")
def login_page(
    request: Request,
    current_user: User | None = Depends(get_optional_current_user),
) -> Response:
    """Muestra el formulario de login."""
    if current_user is not None:
        # Si ya está logueado, lo mandamos directo a la home.
        return RedirectResponse("/", status_code=303)
    return _render(request, "login.html", _base_context(request, None))


@router.post("/login")
def login_submit(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    next: str = Form(default="/"),
    db: Session = Depends(get_db),
) -> Response:
    """Procesa el formulario de login y setea la cookie de sesión."""
    user = authenticate_user(db, email=email, password=password)
    if user is None:
        return _render(
            request,
            "login.html",
            {
                **_base_context(request, None),
                "error": "Incorrect email or password",
                "email": email,
            },
            status_code=400,
        )

    from blog_fastapi.core.security import create_access_token

    token = create_access_token(subject=user.email)
    response = RedirectResponse(_safe_next(next), status_code=303)
    # Cookie HttpOnly: el navegador la guarda pero JavaScript no puede leerla.
    # (mitiga ataques XSS). SameSite=lax sigue permitiendo navegación normal.
    response.set_cookie(
        key=ACCESS_TOKEN_COOKIE,
        value=token,
        httponly=True,
        samesite="lax",
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
    )
    return response


@router.get("/register", name="register")
def register_page(
    request: Request,
    current_user: User | None = Depends(get_optional_current_user),
) -> Response:
    """Muestra el formulario de registro."""
    if current_user is not None:
        return RedirectResponse("/", status_code=303)
    return _render(request, "register.html", _base_context(request, None))


@router.post("/register")
def register_submit(
    request: Request,
    full_name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
) -> Response:
    """Procesa el registro y crea la sesión automáticamente."""
    if get_user_by_email(db, email=email):
        return _render(
            request,
            "register.html",
            {
                **_base_context(request, None),
                "error": "A user with that email is already registered",
                "full_name": full_name,
                "email": email,
            },
            status_code=400,
        )

    # Validamos los datos con los mismos schemas que la API (mensajes simples).
    try:
        user_in = UserCreate(full_name=full_name, email=email, password=password)
    except Exception as exc:
        detail = _validation_error_detail(exc, "Invalid registration data")
        return _render(
            request,
            "register.html",
            {
                **_base_context(request, None),
                "error": detail,
                "full_name": full_name,
                "email": email,
            },
            status_code=400,
        )

    user = create_user(db, user_in=user_in)

    from blog_fastapi.core.security import create_access_token

    token = create_access_token(subject=user.email)
    response = RedirectResponse("/", status_code=303)
    response.set_cookie(
        key=ACCESS_TOKEN_COOKIE,
        value=token,
        httponly=True,
        samesite="lax",
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
    )
    return response


@router.get("/logout", name="logout")
def logout() -> Response:
    """Cierra sesión: borra la cookie."""
    response = RedirectResponse("/", status_code=303)
    response.delete_cookie(ACCESS_TOKEN_COOKIE)
    return response


# ---------------------------------------------------------------------------
# Perfil del usuario autenticado
# ---------------------------------------------------------------------------
@router.get("/profile", name="profile")
def profile_page(
    request: Request,
    current_user: User = Depends(require_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Perfil del usuario autenticado + listado de sus posts (publicados y borradores)."""
    from blog_fastapi.crud.post import get_posts

    my_posts = get_posts(db, skip=0, limit=100, only_published=False, author_id=current_user.id)
    return _render(
        request,
        "profile.html",
        {
            **_base_context(request, current_user),
            "profile_user": {
                "id": current_user.id,
                "full_name": current_user.full_name,
                "email": current_user.email,
                "created_at": format_datetime(current_user.created_at),
            },
            "my_posts": [post_to_dict(p, current_user) for p in my_posts],
        },
    )


@router.post("/profile")
def profile_update(
    request: Request,
    full_name: str = Form(default=""),
    password: str | None = Form(default=None),
    current_user: User = Depends(require_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Permite al usuario actualizar su nombre y/o contraseña."""
    user_in = UserUpdate()
    if full_name:
        user_in.full_name = full_name
    if password:
        user_in.password = password

    updated = update_user(db, db_user=current_user, user_in=user_in)
    return _render(
        request,
        "profile.html",
        {
            **_base_context(request, current_user),
            "profile_user": {
                "id": updated.id,
                "full_name": updated.full_name,
                "email": updated.email,
                "created_at": format_datetime(updated.created_at),
            },
            "message": "Profile updated successfully",
        },
    )


# ---------------------------------------------------------------------------
# Creación / edición / borrado de posts
# ---------------------------------------------------------------------------
@router.get("/posts/new", name="new_post")
def new_post_page(
    request: Request,
    current_user: User = Depends(require_current_user),
) -> Response:
    """Formulario para crear un post nuevo."""
    return _render(request, "post_form.html", {**_base_context(request, current_user)})


@router.post("/posts/new")
def new_post_submit(
    request: Request,
    title: str = Form(...),
    content: str = Form(...),
    summary: str = Form(default=""),
    is_published: bool = Form(default=False),  # checkbox marcado => "on" => True
    current_user: User = Depends(require_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Crea un post nuevo con los datos del formulario."""
    try:
        post_in = PostCreate(
            title=title,
            summary=summary or None,
            content=content,
            is_published=is_published,
        )
    except Exception as exc:
        detail = _validation_error_detail(exc, "Invalid post data")
        form_data = {
            "title": title,
            "summary": summary,
            "content": content,
            "is_published": is_published,
        }
        return _render(
            request,
            "post_form.html",
            {
                **_base_context(request, current_user),
                "error": detail,
                "form_data": form_data,
            },
            status_code=400,
        )

    post = create_post(db, post_in=post_in, author=current_user)
    return RedirectResponse(f"/posts/{post.slug}", status_code=303)


@router.get("/posts/{slug}/edit", name="edit_post")
def edit_post_page(
    slug: str,
    request: Request,
    current_user: User = Depends(require_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Formulario de edición. Solo el autor (o un admin) puede usarlo."""
    post = get_post_by_slug(db, slug)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    if not can_manage_post(current_user, post):
        raise HTTPException(status_code=403, detail="You do not have permission to edit this post")

    return _render(
        request,
        "post_form.html",
        {
            **_base_context(request, current_user),
            "editing": post_to_dict(post, current_user),
        },
    )


@router.post("/posts/{slug}/edit")
def edit_post_submit(
    slug: str,
    request: Request,
    title: str = Form(...),
    content: str = Form(...),
    summary: str = Form(default=""),
    is_published: bool = Form(default=False),
    current_user: User = Depends(require_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Procesa la edición de un post (solo autor o admin)."""
    post = get_post_by_slug(db, slug)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    if not can_manage_post(current_user, post):
        raise HTTPException(status_code=403, detail="You do not have permission to edit this post")

    try:
        post_in = PostUpdate(
            title=title,
            summary=summary or None,
            content=content,
            is_published=is_published,
        )
    except Exception as exc:
        detail = _validation_error_detail(exc, "Invalid post data")
        return _render(
            request,
            "post_form.html",
            {
                **_base_context(request, current_user),
                "editing": post_to_dict(post, current_user),
                "error": detail,
            },
            status_code=400,
        )

    updated = update_post(db, db_post=post, post_in=post_in)
    return RedirectResponse(f"/posts/{updated.slug}", status_code=303)


@router.post("/posts/{slug}/delete")
def post_delete(
    slug: str,
    current_user: User = Depends(require_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Borra un post (solo autor o admin). Los comentarios se borran en cascada."""
    post = get_post_by_slug(db, slug)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    if not can_manage_post(current_user, post):
        raise HTTPException(
            status_code=403, detail="You do not have permission to delete this post"
        )

    delete_post(db, db_post=post)
    return RedirectResponse("/", status_code=303)


# ---------------------------------------------------------------------------
# Comentarios
# ---------------------------------------------------------------------------
@router.post("/posts/{slug}/comments")
def add_comment(
    slug: str,
    request: Request,
    content: str = Form(...),
    current_user: User = Depends(require_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Publica un comentario en un post (requiere login)."""
    post = _get_post_or_404(db, slug)
    try:
        comment_in = CommentCreate(content=content)
    except Exception:
        return RedirectResponse(f"/posts/{slug}?comment_error=1", status_code=303)

    create_comment(db, comment_in=comment_in, post=post, author=current_user)
    return RedirectResponse(f"/posts/{post.slug}#comments", status_code=303)


@router.post("/posts/{slug}/comments/{comment_id}/delete")
def comment_delete(
    slug: str,
    comment_id: int,
    current_user: User = Depends(require_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Borra un comentario (solo su autor o un admin)."""
    post = _get_post_or_404(db, slug)
    comment = get_comment_by_id(db, comment_id)
    if comment is None or comment.post_id != post.id:
        raise HTTPException(status_code=404, detail="Comment not found")
    if not can_manage_comment(current_user, comment):
        raise HTTPException(
            status_code=403, detail="You do not have permission to delete this comment"
        )

    delete_comment(db, db_comment=comment)
    return RedirectResponse(f"/posts/{post.slug}#comments", status_code=303)
