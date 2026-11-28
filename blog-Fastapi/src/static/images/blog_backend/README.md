# Blog API — Backend con FastAPI

Backend completo para un blog: autenticación con JWT, y CRUD de **posts** y
**comentarios**, construido con **FastAPI + SQLAlchemy** y manejado con **uv**.

## 📁 Estructura del proyecto

```
blog_backend/
├── pyproject.toml          # Dependencias del proyecto (uv)
├── .env.example             # Plantilla de variables de entorno
├── app/
│   ├── main.py               # Punto de entrada: crea la app FastAPI
│   ├── core/
│   │   ├── config.py          # Lee configuración desde .env
│   │   └── security.py        # Hash de passwords + creación de JWT
│   ├── db/
│   │   └── database.py        # Conexión a la base de datos (SQLAlchemy)
│   ├── models/                # Tablas de la base de datos (User, Post, Comment)
│   ├── schemas/                # Validación de datos de entrada/salida (Pydantic)
│   ├── crud/                   # Funciones que hablan con la base de datos
│   └── api/
│       ├── deps.py             # Dependencias comunes (usuario autenticado actual)
│       └── routes/             # Endpoints: auth, users, posts, comments
```

## 🚀 Cómo correrlo

### 1. Instalar `uv` (si no lo tenés)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Instalar dependencias

Parado dentro de la carpeta `blog_backend/`:

```bash
uv sync
```

Esto crea un entorno virtual en `.venv/` e instala todo lo listado en
`pyproject.toml` (uv genera además un `uv.lock` para fijar versiones exactas).

### 3. Configurar variables de entorno

```bash
cp .env.example .env
```

Editá `.env` y cambiá al menos `SECRET_KEY` por un valor propio. Podés generar uno con:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 4. Levantar el servidor

```bash
uv run uvicorn app.main:app --reload
```

- `--reload` hace que el servidor se reinicie solo cuando guardás cambios (solo para desarrollo).
- La base de datos SQLite (`blog.db`) y sus tablas se crean automáticamente al arrancar.

### 5. Probar la API

Abrí en el navegador: **http://localhost:8000/docs**

Ahí vas a encontrar la documentación interactiva (Swagger UI) generada
automáticamente por FastAPI, donde podés probar todos los endpoints sin
necesidad de Postman ni curl.

## 🔑 Flujo típico de uso

1. **Registrarte**: `POST /api/auth/register` con `email`, `full_name`, `password`.
2. **Iniciar sesión**: `POST /api/auth/login` (form-data: `username`=email, `password`). Devuelve un `access_token`.
3. En `/docs`, hacé click en el botón **"Authorize"** (arriba a la derecha) y pegá el token para poder probar rutas protegidas.
4. **Crear un post**: `POST /api/posts` (requiere estar autenticado).
5. **Listar posts públicos**: `GET /api/posts` (no requiere login).
6. **Comentar un post**: `POST /api/posts/{slug}/comments` (requiere estar autenticado).

## 🧱 Decisiones de diseño (buenas prácticas aplicadas)

- **Separación en capas**: `models` (tablas) ≠ `schemas` (validación API) ≠ `crud` (acceso a datos) ≠ `routes` (HTTP). Cada capa tiene una sola responsabilidad.
- **Nunca se guardan contraseñas en texto plano**: se hashean con `bcrypt` vía `passlib`.
- **Autenticación stateless con JWT**: el servidor no guarda sesiones; cada request se autentica con el token enviado.
- **Control de permisos por recurso**: solo el autor de un post/comentario (o un superusuario) puede editarlo/borrarlo.
- **Paginación** en el listado de posts (`skip`/`limit`) para no sobrecargar la respuesta.
- **Configuración por variables de entorno** (`pydantic-settings`), nunca hardcodeada.
- **CORS configurado explícitamente**, no abierto a cualquier origen por accidente en producción.

## ⏭️ Posibles siguientes pasos

- Migrar de `Base.metadata.create_all` a **Alembic** para migraciones versionadas (ya está como dependencia).
- Agregar tests con `pytest` + `httpx` (ya están en las dependencias de desarrollo, `uv sync --group dev`).
- Subir imágenes de portada para los posts (ej. usando `python-multipart` + almacenamiento en disco o S3).
- Agregar categorías/tags a los posts.
- Cambiar SQLite por PostgreSQL en producción (solo cambiando `DATABASE_URL`).
