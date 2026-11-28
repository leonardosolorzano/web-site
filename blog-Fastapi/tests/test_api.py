"""
Tests de la API REST (/api/*).

Cubren el flujo principal: registro, login (JWT), CRUD de posts,
comentarios y permisos (solo el autor puede editar/borrar).
"""


def test_health_page(client):
    """La raíz responde con la home del blog."""
    response = client.get("/")
    assert response.status_code == 200
    assert "FastAPI Blog" in response.text


def test_register_creates_user(client):
    payload = {
        "email": "ana@example.com",
        "full_name": "Ana García",
        "password": "supersecret123",
    }
    response = client.post("/api/auth/register", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == payload["email"]
    # La contraseña NUNCA debe aparecer en la respuesta.
    assert "password" not in data
    assert "hashed_password" not in data


def test_register_duplicate_email(client):
    payload = {
        "email": "dup@example.com",
        "full_name": "Dup",
        "password": "supersecret123",
    }
    assert client.post("/api/auth/register", json=payload).status_code == 201
    response = client.post("/api/auth/register", json=payload)
    assert response.status_code == 400


def test_login_returns_token(client):
    client.post(
        "/api/auth/register",
        json={"email": "login@example.com", "full_name": "Login", "password": "supersecret123"},
    )
    response = client.post(
        "/api/auth/login",
        # OAuth2 usa form-data, no JSON.
        data={"username": "login@example.com", "password": "supersecret123"},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post(
        "/api/auth/register",
        json={"email": "wrong@example.com", "full_name": "Wrong", "password": "supersecret123"},
    )
    response = client.post(
        "/api/auth/login",
        data={"username": "wrong@example.com", "password": "not-the-password"},
    )
    assert response.status_code == 401


def _auth_headers(client, email="auth@example.com", password="supersecret123") -> dict:
    """Helper: registra un usuario, hace login y devuelve el header de auth."""
    client.post(
        "/api/auth/register",
        json={"email": email, "full_name": "Auth", "password": password},
    )
    token = client.post("/api/auth/login", data={"username": email, "password": password}).json()[
        "access_token"
    ]
    return {"Authorization": f"Bearer {token}"}


def test_create_post_requires_auth(client):
    response = client.post(
        "/api/posts",
        json={"title": "Sin auth", "content": "no debería funcionar", "is_published": True},
    )
    assert response.status_code == 401


def test_create_and_edit_post_flow(client):
    headers = _auth_headers(client, email="autor@example.com")
    response = client.post(
        "/api/posts",
        json={
            "title": "Mi primer post",
            "summary": "Resumen",
            "content": "Contenido completo del post.",
            "is_published": True,
        },
        headers=headers,
    )
    assert response.status_code == 201
    post = response.json()
    assert post["slug"] == "mi-primer-post"
    assert post["author"]["email"] == "autor@example.com"

    # Editar el título debe regenerar el slug.
    response = client.put(
        f"/api/posts/{post['slug']}",
        json={"title": "Mi segundo título"},
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Mi segundo título"
    assert response.json()["slug"] != "mi-primer-post"


def test_only_author_can_delete_post(client):
    owner = _auth_headers(client, email="owner@example.com")
    intruder = _auth_headers(client, email="intruder@example.com")

    created = client.post(
        "/api/posts",
        json={"title": "Post del owner", "content": "privado", "is_published": True},
        headers=owner,
    ).json()

    # El intruso no puede borrarlo (403).
    response = client.delete(f"/api/posts/{created['slug']}", headers=intruder)
    assert response.status_code == 403

    # El dueño sí (204).
    response = client.delete(f"/api/posts/{created['slug']}", headers=owner)
    assert response.status_code == 204


def test_comments_flow(client):
    headers = _auth_headers(client, email="comentarista@example.com")
    created = client.post(
        "/api/posts",
        json={"title": "Post para comentar", "content": "cuerpo", "is_published": True},
        headers=headers,
    ).json()

    # Crear comentario.
    comment = client.post(
        f"/api/posts/{created['slug']}/comments",
        json={"content": "Excelente artículo"},
        headers=headers,
    )
    assert comment.status_code == 201
    assert comment.json()["author"]["email"] == "comentarista@example.com"

    # Listar comentarios (público, sin auth).
    listing = client.get(f"/api/posts/{created['slug']}/comments")
    assert listing.status_code == 200
    assert len(listing.json()) == 1

    # Borrar el comentario.
    comment_id = comment.json()["id"]
    response = client.delete(f"/api/posts/{created['slug']}/comments/{comment_id}", headers=headers)
    assert response.status_code == 204


def test_drafts_not_public(client):
    headers = _auth_headers(client, email="borrador@example.com")
    created = client.post(
        "/api/posts",
        json={"title": "Borrador", "content": "todavía no publicado", "is_published": False},
        headers=headers,
    ).json()

    # Ver el borrador sin autenticación da 404 (no revelamos su existencia).
    response = client.get(f"/api/posts/{created['slug']}")
    assert response.status_code == 404

    # Tampoco aparece en el listado público.
    listing = client.get("/api/posts")
    slugs = [p["slug"] for p in listing.json()["posts"]]
    assert created["slug"] not in slugs


def test_pagination_shape(client):
    response = client.get("/api/posts?skip=0&limit=2")
    assert response.status_code == 200
    data = response.json()
    # La respuesta paginada incluye los campos que consume el frontend.
    assert {"posts", "total", "skip", "limit", "has_more"} <= set(data.keys())
