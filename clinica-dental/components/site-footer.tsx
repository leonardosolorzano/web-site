import {
  FacebookIcon,
  Icon,
  InstagramIcon,
  WhatsAppIcon,
} from "@/components/icons";
import { nav, site, treatments, whatsappHref } from "@/lib/site";

export function SiteFooter() {
  const year = new Date().getFullYear();

  return (
    <footer className="bg-brand-dark text-cream">
      <div className="container-page py-14 sm:py-16">
        <div className="grid gap-10 md:grid-cols-2 lg:grid-cols-[1.5fr_0.75fr_0.75fr_1.1fr]">
          <div>
            <a
              href="#inicio"
              className="flex items-center gap-3"
              aria-label={`${site.fullName} · Inicio`}
            >
              <span className="grid h-11 w-11 place-items-center rounded-2xl bg-cream/10 text-cream">
                <Icon name="tooth" className="h-6 w-6" />
              </span>
              <span className="leading-tight">
                <span className="block font-display text-xl font-semibold tracking-tight text-white">
                  {site.name}
                </span>
                <span className="block text-[9px] font-semibold uppercase tracking-[0.24em] text-cream/50">
                  Clínica dental
                </span>
              </span>
            </a>

            <p className="mt-5 max-w-xs text-sm leading-relaxed text-cream/60">
              Odontología avanzada y cercana en Puerto Santa Ana, Guayaquil.
              Cuidamos tu sonrisa con la misma atención con la que cuidaríamos
              la nuestra.
            </p>

            <div className="mt-6 flex items-center gap-2">
              <a
                href={site.social.instagram}
                target="_blank"
                rel="noopener noreferrer"
                aria-label="Instagram de Clínica Dental Aurea"
                className="grid h-9 w-9 place-items-center rounded-full border border-white/15 text-cream/70 transition-colors hover:border-white/40 hover:text-white"
              >
                <InstagramIcon className="h-4 w-4" />
              </a>
              <a
                href={site.social.facebook}
                target="_blank"
                rel="noopener noreferrer"
                aria-label="Facebook de Clínica Dental Aurea"
                className="grid h-9 w-9 place-items-center rounded-full border border-white/15 text-cream/70 transition-colors hover:border-white/40 hover:text-white"
              >
                <FacebookIcon className="h-4 w-4" />
              </a>
              <a
                href={whatsappHref}
                target="_blank"
                rel="noopener noreferrer"
                aria-label="WhatsApp de Clínica Dental Aurea"
                className="grid h-9 w-9 place-items-center rounded-full border border-white/15 text-cream/70 transition-colors hover:border-white/40 hover:text-white"
              >
                <WhatsAppIcon className="h-4 w-4" />
              </a>
            </div>
          </div>

          <div>
            <p className="text-[10px] font-semibold uppercase tracking-[0.2em] text-cream/40">
              Tratamientos
            </p>
            <ul className="mt-4 space-y-2.5 text-sm">
              {treatments.slice(0, 4).map((treatment) => (
                <li key={treatment.title}>
                  <a
                    href="#tratamientos"
                    className="text-cream/65 transition-colors hover:text-white"
                  >
                    {treatment.title}
                  </a>
                </li>
              ))}
              <li>
                <a
                  href="#tratamientos"
                  className="text-cream/65 transition-colors hover:text-white"
                >
                  Ver todos
                </a>
              </li>
            </ul>
          </div>

          <div>
            <p className="text-[10px] font-semibold uppercase tracking-[0.2em] text-cream/40">
              La clínica
            </p>
            <ul className="mt-4 space-y-2.5 text-sm">
              {nav
                .filter((item) => item.href !== "#tratamientos")
                .map((item) => (
                  <li key={item.href}>
                    <a
                      href={item.href}
                      className="text-cream/65 transition-colors hover:text-white"
                    >
                      {item.label}
                    </a>
                  </li>
                ))}
              <li>
                <a
                  href="#cita"
                  className="text-cream/65 transition-colors hover:text-white"
                >
                  Primera visita gratis
                </a>
              </li>
            </ul>
          </div>

          <div>
            <p className="text-[10px] font-semibold uppercase tracking-[0.2em] text-cream/40">
              Contacto
            </p>
            <ul className="mt-4 space-y-3 text-sm">
              <li>
                <a
                  href={site.mapsUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-start gap-2.5 text-cream/65 transition-colors hover:text-white"
                >
                  <Icon name="pin" className="mt-0.5 h-4 w-4 shrink-0" />
                  <span className="leading-relaxed">{site.address}</span>
                </a>
              </li>
              <li>
                <a
                  href={site.phoneHref}
                  className="flex items-center gap-2.5 text-cream/65 transition-colors hover:text-white"
                >
                  <Icon name="phone" className="h-4 w-4 shrink-0" />
                  {site.phone}
                </a>
              </li>
              <li>
                <a
                  href={`mailto:${site.email}`}
                  className="flex items-center gap-2.5 text-cream/65 transition-colors hover:text-white"
                >
                  <Icon name="mail" className="h-4 w-4 shrink-0" />
                  {site.email}
                </a>
              </li>
            </ul>

            <a
              href={whatsappHref}
              target="_blank"
              rel="noopener noreferrer"
              className="btn btn-light mt-5 w-full"
            >
              <WhatsAppIcon className="h-4 w-4" />
              Escríbenos por WhatsApp
            </a>
          </div>
        </div>
      </div>

      <div className="border-t border-white/10">
        <div className="container-page flex flex-col gap-2 py-5 text-[11px] leading-relaxed text-cream/45 sm:flex-row sm:items-center sm:justify-between">
          <p>
            © {year} {site.fullName}. Todos los derechos reservados.
          </p>
          <p>Hecho con cariño en Guayaquil · Puerto Santa Ana</p>
        </div>
      </div>
    </footer>
  );
}
