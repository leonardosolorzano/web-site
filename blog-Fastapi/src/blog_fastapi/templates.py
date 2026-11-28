"""
Configuración compartida de Jinja2Templates.

Lo definimos en un módulo aparte para que lo usen tanto las rutas web
(web/routes.py) como el manejador de errores de main.py, sin imports circulares.

La ruta del directorio de templates se resuelve de forma ABSOLUTA a partir
de la ubicación de este archivo (no depende del directorio desde donde se
ejecuta el comando), lo que hace a la app portable.
"""

from pathlib import Path

from fastapi.templating import Jinja2Templates

# src/templates = padre de este archivo (blog_fastapi) -> ... -> templates
# __file__ = src/blog_fastapi/templates.py  =>  parents[1] = src
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))
