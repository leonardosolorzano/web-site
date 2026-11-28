"""
Configuración centralizada de la aplicación.

¿Por qué un archivo así en vez de escribir valores "a mano" en el código?
Porque así:
  1. Podemos cambiar el comportamiento sin tocar código (solo editando el .env).
  2. Evitamos subir secretos (SECRET_KEY del JWT) al repositorio de git.
  3. Tenemos un único lugar de referencia con TODA la configuración posible.

BaseSettings (de pydantic-settings) es una versión especial de un modelo de
Pydantic que además de validar los datos, sabe leerlos automáticamente desde:
  1. Variables de entorno reales del sistema operativo.
  2. Un archivo ".env" (si existe) en el directorio actual.
  3. El valor por defecto que definimos acá.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Cada atributo de esta clase es una variable de configuración del proyecto."""

    # Nombre del proyecto (se muestra como título en la documentación /docs y en el HTML).
    PROJECT_NAME: str = "FastAPI Blog"

    # Versión de la aplicación (sugerido: mantenerla alineada con pyproject.toml).
    VERSION: str = "0.1.0"

    # Cadena de conexión a la base de datos.
    #   SQLite:      "sqlite:///./blog.db"
    #   PostgreSQL:  "postgresql://usuario:clave@localhost:5432/blog"
    DATABASE_URL: str = "sqlite:///./blog.db"

    # Clave secreta usada para firmar los tokens JWT.
    # En producción generala con: python -c "import secrets; print(secrets.token_hex(32))"
    # y guardala en el .env. NUNCA uses el valor default en producción.
    SECRET_KEY: str = "change-me-in-production"

    # Algoritmo de firma del JWT.
    ALGORITHM: str = "HS256"

    # Duración (en minutos) de un token de acceso antes de expirar.
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Configuración del servidor de desarrollo (comando "blog-fastapi").
    # En producción, uvicorn se lanza por separado con estos mismos parámetros.
    HOST: str = "127.0.0.1"
    PORT: int = 8000
    RELOAD: bool = True  # Recarga automática al editar código (solo en desarrollo).

    # Controla si la web permite tema oscuro/claro (demo). No es esencial; dejamos el valor.
    # Orígenes (dominios de frontend) permitidos para llamar a la API (CORS).
    # Se define como string separado por comas en el .env y lo convertimos a lista abajo.
    BACKEND_CORS_ORIGINS: str = "http://localhost:8000,http://localhost:3000"

    # Configuración interna de pydantic-settings:
    #   - env_file: qué archivo leer además de las variables de entorno reales.
    #   - case_sensitive: si es True, "SECRET_KEY" y "secret_key" se tratan distinto.
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)

    @property
    def cors_origins_list(self) -> list[str]:
        """Convierte "http://a.com,http://b.com" en ["http://a.com", "http://b.com"]."""
        return [origin.strip() for origin in self.BACKEND_CORS_ORIGINS.split(",")]


@lru_cache
def get_settings() -> Settings:
    """
    Devuelve la instancia única de Settings.

    @lru_cache evita crear una Settings nueva en cada import/request: Python
    cachea el resultado y reutiliza la misma instancia (patrón "singleton"),
    lo que también permite sobreescribir settings en tests.
    """
    return Settings()


# Exportamos una instancia lista para usar en toda la aplicación.
settings = get_settings()
