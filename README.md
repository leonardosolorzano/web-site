# Web Site

Espacio personal para **apps web y webs básicas**: proyectos de aprendizaje, práctica y vitrina. Aquí se guarda el código de cada proyecto junto con su documentación.

## Proyectos

| Proyecto | Tipo | Stack | Carpeta |
| --- | --- | --- | --- |
| **AgencyMarketingAi** | Sitio corporativo de agencia de marketing (servicios, casos, insights y contacto) | Astro, Tailwind CSS, TypeScript, pnpm | [`AgencyMarketingAi/`](./AgencyMarketingAi) |
| **InformaTech** | Portal de noticias tecnológicas fullstack con panel de administración y flujo editorial | FastAPI, SQLAlchemy, JWT · Next.js, React, Tailwind CSS · SQLite/PostgreSQL, Docker | [`InformaTech/`](./InformaTech) |
| **Vibi** | Web app tipo Instagram (MVP: autenticación, perfil y subida de fotos) | FastAPI, SQLAlchemy, Alembic, JWT · Next.js, React, Tailwind CSS | [`Vibi/`](./Vibi) |
| **blog-Fastapi** | Blog fullstack didáctico con interfaz web y API REST | FastAPI, SQLAlchemy, Jinja2, Bootstrap 5, JWT, pytest, uv | [`blog-Fastapi/`](./blog-Fastapi) |
| **clinica-dental** | Landing page de clínica dental con cita online vía WhatsApp, mapa y WhatsApp flotante | Next.js, React, Tailwind CSS, TypeScript, pnpm | [`clinica-dental/`](./clinica-dental) |

## Cómo usar este repositorio

1. Entra a la carpeta del proyecto que quieras explorar.
2. Revisa su `README.md` para ver requisitos, instalación y ejecución.
3. Usa estos proyectos como referencia de aprendizaje o como base para nuevas ideas.

## Agregar un nuevo proyecto

1. Crea una carpeta con el nombre del proyecto.
2. Incluye un `README.md` con descripción, stack y pasos para ejecutarlo.
3. Añade la fila correspondiente en la tabla de [Proyectos](#proyectos).
4. Haz commit y push a `main`.

## Notas

- Este repositorio incluye el código fuente de los proyectos, pero **no** versiona dependencias ni artefactos generados (`node_modules`, `.venv`, `.next`, etc.).
- Los archivos de entorno (`.env`, `.env.local`) se excluyen por seguridad; usa los archivos de ejemplo cuando existan (`.env.example`).
