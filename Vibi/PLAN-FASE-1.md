# Vibi — Plan Fase 1 (MVP individual)

> App tipo Instagram, **fase individual**: autenticación, foto de perfil y subida de fotos.
> Sin relaciones sociales (sin seguidores, likes ni comentarios entre usuarios) en esta fase.

---

## 1. Visión y alcance de la Fase 1

**Objetivo:** un usuario puede registrarse, iniciar sesión, subir una foto de perfil y publicar fotos que solo él ve en su propio perfil/feed.

**Fuera de alcance (fases posteriores):** follows/seguidores, feed público, likes, comentarios, etiquetas, mensajes, búsquedas.

**Entregable:** una app funcional de extremo a extremo (backend API + frontend) corriendo en local.

---

## 2. Arquitectura propuesta

Dos partes independientes que se comunican por API REST:

```
vibi/                     (raíz del monorepo)
├── src/vibi/             (backend Python — API)
├── vibi-web/             (frontend Next.js 16 + React 19)
└── PLAN-FASE-1.md        (este documento)
```

### Backend (Python)
- **Framework:** FastAPI — asíncrono, tipado con Pydantic, OpenAPI automático, ideal para APIs modernas.
- **ORM:** SQLAlchemy 2.0 (estilo typed/2.0).
- **Base de datos:** PostgreSQL en producción; SQLite para desarrollo rápido local.
- **Migraciones:** Alembic.
- **Autenticación:** JWT (access + refresh tokens) con `python-jose` + `passlib[bcrypt]`.
- **Subida de archivos:** almacenamiento abstraído tras una interfaz (local en dev, S3-compatible en prod).

### Frontend (Next.js)
- **App Router** (ya configurado) con Server Components + Client Components donde haga falta.
- **Tailwind CSS 4** para estilos.
- **Gestión de auth:** cookies httpOnly para el token (vía route handlers del backend) o localStorage + interceptor.
- **Optimización de imágenes:** componente `next/image` con loader propio o dominios configurados.

---

## 3. Decisiones de diseño (confirmar antes de empezar)

1. **¿Auth con cookies httpOnly o JWT en localStorage?**
   - Recomendado: cookies httpOnly (más seguro contra XSS). Requiere backend que emita la cookie.
2. **¿Almacenamiento de imágenes local o en la nube?**
   - Recomendado: empezar local (`/uploads`), abstraer con una interfaz `Storage` para cambiar a S3/R2 después sin tocar lógica.
3. **¿SQLite o PostgreSQL desde el inicio?**
   - Recomendado: SQLite para Fase 1 (cero configuración); migrar a PostgreSQL cuando se acerque producción.
4. **¿Monorepo o repos separados?**
   - Ya es un monorepo. Mantenerlo así y documentar cómo levantar cada parte.

---

## 4. Lista de tareas — Fase 1

### Backend (Python / FastAPI)

- [ ] **B1. Estructura del backend**
  - Definir layout: `routers/`, `models/`, `schemas/`, `services/`, `core/` (config, security, db).
  - Crear `core/config.py` con Pydantic Settings (variables de entorno).

- [ ] **B2. Configurar base de datos y sesión**
  - Engine de SQLAlchemy + `sessionmaker` + dependencia `get_db`.
  - Configurar SQLite para dev (archivo local).

- [ ] **B3. Modelo de datos**
  - `User`: id, username (único), email (único), password_hash, profile_image_url, created_at.
  - `Photo`: id, user_id (FK), image_url, caption, created_at.
  - Sin relaciones entre usuarios (solo `Photo.user -> User`).

- [ ] **B4. Migraciones con Alembic**
  - Inicializar Alembic y conectarlo a los modelos.
  - Generar la primera migración.

- [ ] **B5. Autenticación**
  - Hash de contraseñas con bcrypt (`passlib`).
  - Endpoint `POST /auth/register` (valida email/username únicos).
  - Endpoint `POST /auth/login` (verifica credenciales, emite token).
  - Endpoint `POST /auth/refresh` (renueva access token).
  - Dependencia `get_current_user` que decodifica el JWT.

- [ ] **B6. Endpoints de usuario**
  - `GET /users/me` — perfil del usuario autenticado.
  - `PATCH /users/me` — editar username, email.
  - `POST /users/me/profile-image` — subir foto de perfil.

- [ ] **B7. Endpoints de fotos**
  - `POST /photos` — subir una foto (multipart) con caption opcional.
  - `GET /photos` — listar las fotos del usuario autenticado.
  - `DELETE /photos/{id}` — borrar una foto propia.

- [ ] **B8. Servicio de almacenamiento (Storage)**
  - Interfaz `Storage` con métodos `save(file) -> url` y `delete(url)`.
  - Implementación `LocalStorage` (escribe en disco y sirve vía static).
  - Validar tipo MIME (solo imágenes) y tamaño máximo.

- [ ] **B9. Configuración CORS y seguridad**
  - Permitir origen del frontend en dev (`localhost:3000`).
  - Validación de entrada con Pydantic en todos los endpoints.
  - Rate limiting básico en login/register (opcional, `slowapi`).

- [ ] **B10. Documentación y scripts**
  - Confirmar que `/docs` (Swagger) queda usable.
  - Documentar cómo levantar el backend en el README.

### Frontend (Next.js)

- [ ] **F1. Limpieza de la plantilla**
  - Reemplazar `app/page.tsx` por una landing/feed vacío.
  - Quitar logos y texto de ejemplo de `create-next-app`.

- [ ] **F2. Estructura de carpetas (App Router)**
  - `app/(auth)/login/page.tsx`, `app/(auth)/register/page.tsx`.
  - `app/(app)/profile/page.tsx`, `app/(app)/upload/page.tsx`.
  - `app/api/` solo si se necesita un proxy/BFF (opcional).

- [ ] **F3. Cliente HTTP y tipos**
  - Capa de API tipada (`lib/api.ts`) con fetch wrapper.
  - Tipos TypeScript compartidos que espejen los schemas del backend.

- [ ] **F4. Estado de autenticación**
  - Context/hook de sesión (`useAuth`).
  - Proteger rutas privadas (redirigir a `/login` si no hay sesión).
  - Persistir sesión (cookie o localStorage según la decisión del punto 3).

- [ ] **F5. Páginas de auth**
  - Formulario de registro con validación (Zod + react-hook-form).
  - Formulario de login con validación.
  - Mensajes de error claros y accesibles.

- [ ] **F6. Página de perfil**
  - Mostrar username, email y foto de perfil.
  - Formulario para subir/cambiar foto de perfil (preview antes de enviar).
  - Formulario para editar username/email.

- [ ] **F7. Subida de fotos**
  - Página de upload con drag-and-drop o selector de archivo.
  - Preview de la imagen + campo de caption.
  - Validación de tipo/tamaño en el cliente antes de enviar.

- [ ] **F8. Feed propio**
  - Grid de las fotos del usuario con `next/image`.
  - Caption debajo de cada foto.
  - Opción de eliminar foto (con confirmación).

- [ ] **F9. Diseño base y UX**
  - Layout con navbar/header (avatar, links a perfil/upload, logout).
  - Tema claro/oscuro (Tailwind ya lo soporta).
  - Estados de carga y error en todas las llamadas a la API.

### Integración y verificación

- [ ] **I1.** Conectar frontend con backend en local (variables de entorno `NEXT_PUBLIC_API_URL`).
- [ ] **I2.** Flujo completo manual: registrar → login → subir foto de perfil → subir foto → verla en el feed.
- [ ] **I3.** Documentar cómo levantar todo junto en el README raíz.

---

## 5. Buenas prácticas y tips

### Seguridad
- **Nunca** guardes contraseñas en texto plano: usa bcrypt o argon2.
- Usa **variables de entorno** para secretos (JWT secret, DB URL, credenciales de storage). Nunca los commitees. Añade `.env` al `.gitignore`.
- **Valida todo input** en el backend con Pydantic, incluso si el frontend ya valida (el frontend se puede bypasar).
- Limita **tamaño y tipo** de archivos subidos (ej. max 5 MB, solo `image/jpeg`, `image/png`, `image/webp`).
- Usa **HTTPS** en producción; las cookies de auth deben tener `httpOnly`, `secure` y `sameSite=lax|strict`.
- No expongas detalles internos en los mensajes de error (ej. "usuario o contraseña incorrectos" en vez de "el usuario no existe").

### Backend
- **Separa capas:** routers (HTTP) → servicios (lógica) → repositorios/models (datos). Evita meter SQL en los routers.
- Maneja errores de forma centralizada con handlers de FastAPI (`@app.exception_handler`).
- Usa **sesiones de DB por request** (dependencia `get_db` que abre y cierra la sesión).
- Versiona tu API (`/api/v1/...`) desde el inicio para no romper clientes después.
- Escribe tests mínimos para auth y subida de archivos (pytest).

### Frontend
- Prefiere **Server Components** por defecto; usa `"use client"` solo donde necesites estado/eventos.
- Usa `next/image` siempre para fotos (optimización, lazy load, formatos modernos). Configura `remotePatterns` en `next.config.ts`.
- Centraliza la **validación de formularios** (Zod) y reutiliza los schemas entre cliente y (idealmente) servidor.
- Maneja **estados de carga y error** en cada llamada. Un botón de submit debe deshabilitarse mientras espera respuesta.
- Usa rutas relativas y grupos de ruta `(auth)`/`(app)` para separar layouts sin afectar la URL.
- **No** guardes tokens sensibles en localStorage si puedes usar cookies httpOnly.

### Generales
- **Commits pequeños y atómicos**, con mensajes claros. Un feature = idealmente un PR.
- Mantén un **`.env.example`** con variables vacías para que cualquiera sepa qué configurar.
- Documenta en el README: requisitos, cómo instalar, cómo levantar backend y frontend, variables de entorno.
- Define el **`.gitignore`** bien: `__pycache__/`, `.venv/`, `uploads/`, `.env`, `node_modules/`, `.next/`.
- Sigue un **linter/formatter**: `ruff` para Python, `eslint` + `prettier` para TS (Next ya trae eslint).

---

## 6. Orden sugerido de ejecución

1. B1 → B2 → B3 → B4 (base del backend lista y migra).
2. B5 (auth funciona: register + login + proteger rutas).
3. B8 (Storage, para poder subir imágenes).
4. B6 (perfil + foto de perfil).
5. B7 (fotos).
6. B9 → B10 (seguridad y docs del backend).
7. F1 → F2 → F3 → F4 (frontend base + auth).
8. F5 (páginas de login/register conectadas al backend).
9. F6 → F7 → F8 (perfil, upload, feed).
10. F9 → I1 → I2 → I3 (pulido e integración final).

---

## 7. Próximas fases (fuera de alcance ahora)

- **Fase 2:** follows/seguidores y feed público.
- **Fase 3:** likes, comentarios, notificaciones.
- **Fase 4:** mensajes directos, búsquedas, hashtags.
- **Fase 5:** despliegue a producción (CI/CD, almacenamiento S3/R2, PostgreSQL gestionado).
