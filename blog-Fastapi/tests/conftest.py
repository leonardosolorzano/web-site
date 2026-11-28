"""
Configuración de pytest.

Antes de importar la app, apuntamos la base de datos a un archivo de prueba
para NO tocar la base de desarrollo. La engine de SQLAlchemy se crea al
importar blog_fastapi.database, así que el env var debe setearse acá primero.
"""

import os
import sys
from pathlib import Path

# Directorio "src" debe estar en el path para importar "blog_fastapi".
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

# Base de datos de prueba aislada (se borra al final de la sesión).
TEST_DB = Path(__file__).resolve().parent / "test_blog.db"
os.environ["DATABASE_URL"] = f"sqlite:///{TEST_DB}"
os.environ["SECRET_KEY"] = "test-secret-key-not-for-production"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

import blog_fastapi.models  # noqa: E402, F401  (registra las tablas)
from blog_fastapi.main import app  # noqa: E402


@pytest.fixture(scope="session")
def client():
    """Cliente de prueba que arranca/apaga la app (corre el lifespan)."""
    with TestClient(app) as c:
        yield c


def pytest_sessionfinish(session, exitstatus):
    """Limpia el archivo de base de datos de prueba al terminar la sesión."""
    if TEST_DB.exists():
        TEST_DB.unlink()
