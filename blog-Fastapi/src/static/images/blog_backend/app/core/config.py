"""
Este módulo centraliza TODA la configuración de la aplicación.

¿Por qué hacemos esto en vez de escribir valores "a mano" en el código?
Porque así:
  1. Podemos cambiar configuración sin tocar código (solo editando el .env).
  2. Evitamos subir secretos (contraseñas, claves) al repositorio de git.
  3. Tenemos un solo lugar de referencia para saber qué configuración existe.
"""

# BaseSettings es una clase especial de pydantic-settings que, además de
# validar los datos como un modelo normal de Pydantic, sabe leer valores
# automáticamente desde variables de entorno o desde un archivo .env.
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Cada atributo de esta clase representa una variable de configuración.
    Pydantic intentará llenarlos leyendo (en este orden de prioridad):
      1. Variables de entorno reales del sistema operativo.
      2. El archivo .env que indicamos en "model_config".
      3. El valor por defecto que escribamos aquí (si lo hay).
    """

    # Nombre del proyecto, se usa por ejemplo en el título de la documentación /docs
    PROJECT_NAME: str = "Blog API"

    # Cadena de conexión a la base de datos.
    # Ejemplo SQLite: "sqlite:///./blog.db"
    # Ejemplo PostgreSQL: "postgresql://user:pass@host:5432/dbname"
    DATABASE_URL: str = "sqlite:///./blog.db"

    # Clave secreta para firmar los JWT. Debe ser larga, aleatoria y privada.
    SECRET_KEY: str = "change-me"

    # Algoritmo criptográfico usado para firmar/verificar el JWT.
    ALGORITHM: str = "HS256"

    # Cuántos minutos dura un token de acceso antes de expirar.
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Orígenes (dominios) que tienen permitido llamar a esta API desde un navegador.
    # Se define como string separado por comas en el .env y lo convertimos a lista abajo.
    BACKEND_CORS_ORIGINS: str = "http://localhost:3000,http://localhost:5173"

    @property
    def cors_origins_list(self) -> list[str]:
        """
        Convierte el string "http://a.com,http://b.com" en una lista de Python
        ["http://a.com", "http://b.com"], que es lo que espera el middleware de CORS.
        La usamos como "property" para poder llamarla como settings.cors_origins_list
        sin paréntesis extra y sin duplicar la lógica en varios lugares.
        """
        return [origin.strip() for origin in self.BACKEND_CORS_ORIGINS.split(",")]

    # Configuración interna de pydantic-settings:
    # - env_file: qué archivo leer además de las variables de entorno reales.
    # - case_sensitive: si True, "SECRET_KEY" y "secret_key" se tratan distinto.
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)


# Creamos UNA sola instancia de Settings al importar este módulo.
# Como Python cachea los módulos importados, esta misma instancia
# se reutiliza en toda la aplicación (patrón "singleton" simple).
settings = Settings()
