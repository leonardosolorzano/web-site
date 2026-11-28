import { Icon } from "@/components/icons";
import { site } from "@/lib/site";

const transportFeatures = [
  "Junto al río Guayas",
  "Metrovía y taxis en la zona",
  "Parqueo en la zona",
  "Acceso adaptado",
];

export function Location() {
  return (
    <section
      id="ubicacion"
      className="scroll-mt-28 border-t border-line/70 bg-white/60 py-20 sm:py-24"
    >
      <div className="container-page">
        <div className="flex flex-col justify-between gap-6 lg:flex-row lg:items-end">
          <div>
            <p className="eyebrow">Ubicación</p>
            <h2 className="mt-3 max-w-2xl font-display text-3xl leading-[1.08] tracking-[-0.025em] text-ink sm:text-4xl lg:text-[2.9rem]">
              Frente al río, en el corazón de Puerto Santa Ana.
            </h2>
            <p className="mt-4 max-w-xl text-sm leading-relaxed text-ink-soft">
              Estamos en Av. Numa Pompilio Llona, a pocos minutos del Malecón y
              del centro de Guayaquil. Fácil de llegar en taxi, Metrovía o con
              tu propio carro.
            </p>
          </div>

          <a
            href={site.mapsUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn-primary shrink-0"
          >
            Abrir en Google Maps
            <Icon name="arrow" className="h-4 w-4" />
          </a>
        </div>

        <div className="mt-10 grid gap-5 lg:grid-cols-[0.82fr_1.18fr]">
          <div className="flex flex-col rounded-[1.75rem] border border-line bg-white p-6 shadow-card sm:p-7">
            <div className="flex items-start gap-3">
              <span className="grid h-11 w-11 shrink-0 place-items-center rounded-2xl bg-brand-soft text-brand">
                <Icon name="pin" className="h-5 w-5" />
              </span>
              <div>
                <p className="text-[10px] font-semibold uppercase tracking-[0.18em] text-ink-soft">
                  Dirección
                </p>
                <p className="mt-1 text-sm font-semibold leading-relaxed text-ink">
                  {site.address}
                </p>
              </div>
            </div>

            <div className="mt-5 space-y-2 border-t border-line pt-5">
              <a
                href={site.phoneHref}
                className="flex items-center gap-2.5 text-sm text-ink-soft transition-colors hover:text-brand"
              >
                <Icon name="phone" className="h-4 w-4 text-brand" />
                {site.phone}
              </a>
              <a
                href={`mailto:${site.email}`}
                className="flex items-center gap-2.5 text-sm text-ink-soft transition-colors hover:text-brand"
              >
                <Icon name="mail" className="h-4 w-4 text-brand" />
                {site.email}
              </a>
              <p className="flex items-start gap-2.5 text-sm text-ink-soft">
                <Icon name="clock" className="mt-0.5 h-4 w-4 shrink-0 text-brand" />
                Lun–Vie 9:00–20:00 · Sáb 9:00–14:00
              </p>
            </div>

            <div className="mt-5 flex flex-wrap gap-2 border-t border-line pt-5">
              {transportFeatures.map((feature) => (
                <span
                  key={feature}
                  className="rounded-full bg-cream px-3 py-1.5 text-[11px] font-medium text-ink-soft"
                >
                  {feature}
                </span>
              ))}
            </div>

            <p className="mt-auto pt-5 text-xs leading-relaxed text-ink-soft">
              {site.transport}. Si vienes por primera vez, escríbenos y te
              enviamos la ubicación exacta de la entrada.
            </p>
          </div>

          <div className="overflow-hidden rounded-[1.75rem] border border-line bg-white shadow-card">
            <iframe
              src={site.mapsEmbed}
              title="Mapa de ubicación de Clínica Dental Aurea en Puerto Santa Ana, Guayaquil"
              loading="lazy"
              allowFullScreen
              referrerPolicy="no-referrer-when-downgrade"
              className="h-[340px] w-full border-0 sm:h-[420px] lg:h-[460px]"
            />
            <div className="flex flex-col gap-2 border-t border-line px-5 py-4 sm:flex-row sm:items-center sm:justify-between">
              <div>
                <p className="text-sm font-semibold text-ink">
                  {site.fullName}
                </p>
                <p className="text-xs text-ink-soft">
                  Puerto Santa Ana · Guayaquil, Ecuador
                </p>
              </div>
              <a
                href={site.mapsUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="link-arrow"
              >
                Cómo llegar
                <Icon name="arrow" className="h-3.5 w-3.5" />
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
