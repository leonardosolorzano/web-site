# web-site

Repositorio paraguas de proyectos web: aplicaciones web fullstack, web apps y sitios web normales (landings, portales y sitios corporativos).

Cada proyecto tiene su propio repositorio, historial y despliegue. Aquí se mantiene el índice y la documentación general de la colección; el código de cada proyecto **no** se versiona en este repo.

## Proyectos

| Proyecto | Tipo | Stack | Repositorio |
| --- | --- | --- | --- |
| **AgencyMarketingAi** | Sitio corporativo de agencia de marketing (servicios, casos, insights y contacto) | Astro 7, Tailwind CSS 4, TypeScript, pnpm | [leonardosolorzano/AgencyMarketingAi](https://github.com/leonardosolorzano/AgencyMarketingAi) |
| **InformaTech** | Portal de noticias tecnológicas fullstack con panel de administración y flujo editorial | FastAPI, SQLAlchemy, JWT · Next.js 16, React 19, Tailwind CSS 4 · SQLite/PostgreSQL, Docker | [leonardosolorzano/InformaTech](https://github.com/leonardosolorzano/InformaTech) |
| **Vibi** | Web app tipo Instagram (MVP: autenticación, perfil y subida de fotos) — en desarrollo | FastAPI, SQLAlchemy, Alembic, JWT · Next.js 16, React 19, Tailwind CSS 4 | [leonardosolorzano/Vibi](https://github.com/leonardosolorzano/Vibi) |
| **blog-Fastapi** | Blog fullstack didáctico con interfaz web y API REST (proyecto de aprendizaje) | FastAPI, SQLAlchemy, Jinja2, Bootstrap 5, JWT, pytest, uv | [leonardosolorzano/blog-Fastapi](https://github.com/leonardosolorzano/blog-Fastapi) |
| **clinica-dental** | Landing page de clínica dental con cita online vía WhatsApp, mapa y WhatsApp flotante | Next.js 16, React 19, Tailwind CSS 4, TypeScript, pnpm | [leonardosolorzano/clinica-dental](https://github.com/leonardosolorzano/clinica-dental) |

### Cómo trabajar con un proyecto

Clona el repositorio del proyecto que quieras y sigue las instrucciones de su propio `README.md`:

```bash
git clone https://github.com/leonardosolorzano/<proyecto>.git
cd <proyecto>
```

Los requisitos varían por proyecto: los de Astro/Next.js usan **pnpm**, los de FastAPI usan **Python** (con `uv` o `pip`/`requirements.txt` según cada caso).

### Agregar un proyecto

1. Crea el repositorio individual del proyecto (web app, fullstack o sitio web).
2. Añade una fila en la tabla de [Proyectos](#proyectos) con su tipo, stack y enlace.
3. Commitea y pushea este README a `main`.

Las carpetas de proyectos que puedas ver en tu copia local son clones independientes; este repositorio solo versiona este README.
