# Clínica Dental Aurea

Landing page moderna para una clínica dental en **Puerto Santa Ana, Guayaquil**. Incluye:

- Diseño responsive con Next.js, React y Tailwind CSS.
- Botón flotante de WhatsApp **abajo a la derecha** que aparece al hacer scroll.
- Mapa de Google con la ubicación de la clínica.
- Imágenes de la clínica y del equipo.
- Formulario de **cita online** que envía los datos a WhatsApp.

No incluye páginas adicionales ni panel de administración por el momento.

## Stack

- [Next.js 16](https://nextjs.org/) (App Router, Turbopack)
- React 19
- Tailwind CSS 4
- TypeScript
- `next/font` con Fraunces + Manrope

## Puesta en marcha

Requisitos: Node.js 20.9 o superior y pnpm.

```bash
pnpm install
pnpm dev
```

Abre [http://localhost:3000](http://localhost:3000).

Para producción:

```bash
pnpm build
pnpm start
```

Para revisar el código:

```bash
pnpm lint
```

## Personalización

Casi todos los datos del negocio están centralizados en **`lib/site.ts`**:

| Campo | Qué cambia |
| --- | --- |
| `name`, `fullName`, `tagline`, `description` | Nombre, marca y descripción |
| `phone`, `phoneHref` | Teléfono visible y enlace `tel:` |
| `whatsapp`, `whatsappNumber` | Número visible y número para `wa.me` (sin `+` ni espacios) |
| `email` | Correo de contacto |
| `address`, `addressShort` | Dirección completa y versión corta |
| `mapsUrl`, `mapsEmbed` | Enlace y mapa embebido de Google Maps |
| `hours`, `transport` | Horario y cómo llegar |
| `social` | Instagram y Facebook |
| `treatments` | Tarjetas de tratamientos |
| `stats`, `values` | Cifras y ventajas de la clínica |
| `timeSlots` | Horas disponibles en el formulario |

> **Importante:** el nombre, teléfonos, correo, dominio y redes sociales son datos de ejemplo. Cámbialos antes de publicar.

Si cambias de dirección, actualiza también:

1. `site.address`, `site.mapsUrl` y `site.mapsEmbed` en `lib/site.ts`.
2. El JSON-LD de `app/page.tsx` (dirección y coordenadas).
3. Los metadatos de `app/layout.tsx`.

## Botón de WhatsApp

Archivo: `components/whatsapp-button.tsx`.

- Posición fija abajo a la derecha.
- Empieza oculto y aparece cuando `window.scrollY > 420`.
- Cambia el umbral en la constante `420` del listener de scroll.
- Usa `site.whatsappNumber` y `site.whatsappMessage` de `lib/site.ts`.

## Cita online

Archivo: `components/appointment-form.tsx`.

- Valida nombre, teléfono, tratamiento, fecha, hora y consentimiento.
- Solo permite fechas desde hoy.
- Los domingos no muestra horas y bloquea el envío.
- Los sábados limita las horas a la mañana (9:00–14:00).
- Al enviar, genera un mensaje con todos los datos y abre `wa.me` en una pestaña nueva.
- Muestra un panel de confirmación con opción de abrir WhatsApp de nuevo o crear otra solicitud.

**No guarda citas en una base de datos.** Si más adelante quieres persistirlas, reemplaza el `window.open` de `handleSubmit` por una Server Action o una llamada a tu API/CRM. El README del formulario puede servir de guía: los datos ya están tipados en `FormValues`.

## Mapa de Google

Archivo: `components/sections/location.tsx`.

El mapa usa el embed sin API key:

```text
https://www.google.com/maps?q=...&z=16&hl=es&output=embed
```

Se configura en `lib/site.ts` (`mapsEmbed`) y el botón "Cómo llegar" usa `mapsUrl`.

## Imágenes

Están en `public/images/`:

- `hero-clinic.jpg`
- `dentist-patient.jpg`
- `clinic-interior.jpg`
- `tools.jpg`

Son fotografías de Unsplash usadas como demostración. Reemplázalas por fotos reales de la clínica manteniendo los nombres o actualizando las rutas en:

- `components/sections/hero.tsx`
- `components/sections/about.tsx`

Recuerda actualizar también los textos `alt` si cambia el contenido de las fotos.

## Estructura

```text
app/
  globals.css        Tokens de diseño, estilos base y componentes
  icon.svg           Favicon
  layout.tsx         Fuentes, metadatos y estructura raíz
  page.tsx           Composición de la landing + JSON-LD
components/
  appointment-form.tsx
  icons.tsx
  site-footer.tsx
  site-header.tsx
  whatsapp-button.tsx
  sections/
    about.tsx
    booking.tsx
    hero.tsx
    location.tsx
    services.tsx
lib/
  site.ts            Datos centralizados del negocio
public/images/       Fotografías
```

## Accesibilidad y rendimiento

- Enlace "Saltar al contenido".
- Formulario con etiquetas, `aria-invalid`, mensajes de error asociados y foco en el primer campo inválido.
- Navegación con `aria-current`, menú móvil con `aria-expanded`.
- Imágenes con `alt`, mapa con `title`.
- Soporte para `prefers-reduced-motion`.
- Escaneo con axe-core sin violaciones.
- Imágenes optimizadas con `next/image` y mapa con carga diferida.
