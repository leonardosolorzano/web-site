"""
Tests de la capa WEB (páginas HTML y flujo de sesión por cookie).

Verifican que las páginas se renderizan y que el login web setea la cookie
HttpOnly que autentica el resto de la navegación.
"""


def test_home_page_renders(client):
    """La home se renderiza correctamente (con o sin posts existentes)."""
    response = client.get("/")
    assert response.status_code == 200
    assert "FastAPI Blog" in response.text


def test_login_page_renders(client):
    response = client.get("/login")
    assert response.status_code == 200
    assert 'name="email"' in response.text


def test_register_page_renders(client):
    response = client.get("/register")
    assert response.status_code == 200
    assert 'name="full_name"' in response.text


def test_profile_requires_login(client):
    # Sin cookie de sesión, redirige al login (303).
    response = client.get("/profile", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"].startswith("/login")


def test_web_login_sets_cookie(client):
    client.post(
        "/api/auth/register",
        json={"email": "web@example.com", "full_name": "Web User", "password": "supersecret123"},
    )

    response = client.post(
        "/login",
        data={"email": "web@example.com", "password": "supersecret123", "next": "/"},
        follow_redirects=False,
    )
    # Redirección a la home + cookie de sesión.
    assert response.status_code == 303
    assert response.headers["location"] == "/"
    set_cookie = response.headers.get("set-cookie")
    assert "access_token" in set_cookie
    assert "HttpOnly" in set_cookie


def test_authed_profile_page(client):
    client.post(
        "/api/auth/register",
        json={"email": "perfil@example.com", "full_name": "Perfil", "password": "supersecret123"},
    )
    # Login web; sin seguir la redirección, para verificar el 303.
    response = client.post(
        "/login",
        data={"email": "perfil@example.com", "password": "supersecret123", "next": "/"},
        follow_redirects=False,
    )
    assert response.status_code == 303

    # Ya con cookie, el perfil carga y muestra el nombre.
    response = client.get("/profile")
    assert response.status_code == 200
    assert "Perfil" in response.text


def test_web_create_post_and_view(client):
    client.post(
        "/api/auth/register",
        json={
            "email": "autorweb@example.com",
            "full_name": "Autor Web",
            "password": "supersecret123",
        },
    )
    client.post(
        "/login",
        data={"email": "autorweb@example.com", "password": "supersecret123", "next": "/"},
    )

    # Crear post publicado desde el formulario.
    response = client.post(
        "/posts/new",
        data={
            "title": "Post desde la web",
            "summary": "Resumen web",
            "content": "Contenido web",
            "is_published": "on",  # checkbox marcado
        },
        follow_redirects=False,
    )
    assert response.status_code == 303
    assert response.headers["location"] == "/posts/post-desde-la-web"

    # La página de detalle muestra el contenido.
    response = client.get("/posts/post-desde-la-web")
    assert response.status_code == 200
    assert "Post desde la web" in response.text
    assert "Contenido web" in response.text


def test_public_profile_page(client):
    client.post(
        "/api/auth/register",
        json={
            "email": "publico@example.com",
            "full_name": "Usuario Público",
            "password": "supersecret123",
        },
    )
    # Obtenemos el id del usuario vía su email creando un post... más simple:
    # consultamos el perfil público por el id (lo buscamos en la API /users/me).
    token = client.post(
        "/api/auth/login",
        data={"username": "publico@example.com", "password": "supersecret123"},
    ).json()["access_token"]
    me = client.get("/api/users/me", headers={"Authorization": f"Bearer {token}"}).json()

    response = client.get(f"/users/{me['id']}")
    assert response.status_code == 200
    assert "Usuario Público" in response.text
