<div align="center">

# 📝 FastAPI Blog

Un blog completo hecho con **FastAPI**, **SQLAlchemy** y **JWT**: autenticación,
posts, comentarios, perfil de usuario **y** una API REST lista para consumir.

Hecho como **proyecto didáctico paso a paso**: cada archivo está explicado con
comentarios en español para que se entienda *qué* hace y *por qué*.

</div>

## ✨ Características

**Interfaz web (HTML server-rendered con Jinja2)**
- Home con posts publicados y paginación "Load more" (consume la propia API).
- Detalle de post con comentarios y formulario para comentar.
- Registro, login y logout con **cookie HttpOnly** (`SameSite=Lax`) + JWT.
- Perfil propio, perfil público de cualquier usuario, editar/borrar tus posts.
- Tema claro/oscuro/auto con Bootstrap 5.3.

**API REST (`/api`, documentada en `/docs`)**
- Auth con **JWT** (OAuth2 password flow): `register`, `login`, `users/me`.
- CRUD completo de posts y comentarios con permisos por rol:
  solo el autor (o un admin) puede editar/borrar su contenido.
- Paginación `skip`/`limit` con `has_more` para el frontend.
- Passwords hasheadas con **bcrypt** (nunca se guarda el texto plano ni el hash
  se expone en las respuestas).

## 🛠️ Stack

| Capa | Tecnología |
|---|---|
| Framework | [FastAPI](https://fastapi.tiangolo.com/) |
| Base de datos | SQLAlchemy 2.0 + SQLite (cambiable a PostgreSQL vía `.env`) |
| Autenticación | JWT (python-jose) + bcrypt (passlib), cookie para la web |
| Frontend | Jinja2 + Bootstrap 5 + JavaScript vanilla |
| Reproducible | [uv](https://docs.astral.sh/uv/) (gestor de dependencias) |
| Calidad | ruff (linter) + pytest + TestClient |

## 🚀 Puesta en marcha

Requisito: [uv](https://docs.astral.sh/uv/) instalado.

```bash
# 1. Clonar y entrar
git clone https://github.com/LEONARDO-DEV/blog-Fastapi.git
cd blog-Fastapi

# 2. Instalar dependencias (crea .venv + blog.db automáticamente)
uv sync

# 3. Configuración
cp .env.example .env        # ajustá SECRET_KEY (ver abajo)

# 4. Datos de ejemplo (opcional pero recomendado)
uv run python scripts/seed.py
#   admin@example.com / admin12345   (superusuario)
#   demo@example.com  / demo12345

# 5. Levantar el servidor
uv run blog-fastapi          # http://localhost:8000 (web: /, API: /docs)
```

> General una `SECRET_KEY` propia: `python -c "import secrets; print(secrets.token_hex(32))"`.

## 📁 Estructura

```
blog-Fastapi/
├── src/
│   ├── blog_fastapi/            # Código de la aplicación
│   │   ├── main.py              # App FastAPI (lifespan, CORS, routers, errors)
│   │   ├── config.py            # Settings (pydantic-settings, lee .env)
│   │   ├── database.py          # Engine + Sesión + Base + get_db
│   │   ├── core/                # security.py (hash + JWT), config mismo paquete
│   │   ├── models/              # Modelos SQLAlchemy (User, Post, Comment)
│   │   ├── schemas/             # Schemas Pydantic (validación entrada/salida)
│   │   ├── crud/                # Funciones CRUD (capa de datos)
│   │   ├── api/                 # API REST: deps + routes (auth, users, posts, comments)
│   │   ├── services/            # Lógica de presentación para las páginas web
│   │   └── web/                 # Rutas HTML + dependencias (cookie/sesión)
│   ├── templates/               # Templates Jinja2
│   └── static/                  # CSS, JS e imágenes
├── scripts/                     # seed.py (datos de ejemplo)
├── tests/                       # pytest: conftest + API + rutas web
└── pyproject.toml               # Configuración del proyecto y herramientas
```

## ⚙️ Variables de entorno (`.env`)

| Variable | Descripción | Ejemplo |
|---|---|---|
| `DATABASE_URL` | Conexión a la base de datos | `sqlite:///./blog.db` |
| `SECRET_KEY` | Clave para firmar JWT (¡cambiarla!) | `cambia-esta-clave...` |
| `ALGORITHM` | Algoritmo JWT | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Minutos de validez del token | `60` |
| `BACKEND_CORS_ORIGINS` | Orígenes permitidos (CORS), separados por coma | `http://localhost:5173,http://localhost:3000` |

## 🔌 Endpoints principales

```
POST /api/auth/register        # Crear cuenta
POST /api/auth/login           # Login (form OAuth2) → JWT
GET  /api/users/me             # Perfil del usuario autenticado
GET  /api/posts                # Lista posts publicados (paginado)
POST /api/posts                # Crear post (requiere auth)
GET  /api/posts/{slug}         # Detalle de un post
PUT  /api/posts/{slug}         # Editar post (autor/admin)
DELETE /api/posts/{slug}       # Borrar post (autor/admin)
GET  /api/posts/{slug}/comments          # Comentarios del post
POST /api/posts/{slug}/comments          # Nuevo comentario (auth)
DELETE /api/posts/{slug}/comments/{id}   # Borrar comentario (autor/admin)
```

## ✅ Decisiones de diseño (buenas prácticas)

- **Separación por capas**: `models` ≠ `schemas` ≠ `crud` ≠ `routes`, cada una
  con una única responsabilidad → más fácil de testear y evolucionar.
- **Contraseñas**: nunca en texto plano, siempre `bcrypt`; nunca se exponen
  (ni siquiera el hash) en las respuestas JSON.
- **Auth stateless con JWT**: la API usa `Authorization: Bearer` y la web una
  cookie `HttpOnly`, reutilizando el mismo token.
- **Permisos por recurso**: editar/borrar requiere ser autor o superusuario.
- **Paginación** en la API y "Load more" en la web, sin cargar todo de golpe.
- **SSR**: las páginas se renderizan en el servidor (mejor SEO) y consumen la
  misma API para paginación y acciones dinámicas.
- **Config por variables de entorno** (pydantic-settings), sin secretos en código.
- **CORS configurado explícitamente**, no abierto a cualquier origen.

## 🧪 Tests

```bash
uv run pytest -q     # 19 tests: API + flujos web (login, posts, comentarios, perfil)
uv run ruff check .  # lint
```

## 🗺️ Roadmap (siguientes pasos sugeridos)

- [ ] Migraciones con Alembic (en lugar de `create_all`).
- [ ] Subir imagen de perfil / portada de posts (con `python-multipart`).
- [ ] Categorías o etiquetas para los posts.
- [ ] PostgreSQL como base para producción.
- [ ] `like`/`voto` en posts y comentarios.
- [ ] Rate limiting y tests de seguridad.

## 📄 Licencia

Distribuido bajo [MIT License](LICENSE).

---

Hecho con ❤️ por [Leonardo](https://github.com/LEONARDO-DEV).
