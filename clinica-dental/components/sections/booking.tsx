import { AppointmentForm } from "@/components/appointment-form";
import { Icon, WhatsAppIcon } from "@/components/icons";
import { site, whatsappHref } from "@/lib/site";

export function Booking() {
  return (
    <section id="cita" className="scroll-mt-28 pb-20 pt-2 sm:pb-24">
      <div className="container-page">
        <div className="overflow-hidden rounded-[2.25rem] bg-brand-dark shadow-soft sm:rounded-[2.5rem]">
          <div className="grid lg:grid-cols-[0.92fr_1.08fr]">
            <div className="relative overflow-hidden p-7 text-cream sm:p-10 lg:p-12">
              <div
                aria-hidden="true"
                className="pointer-events-none absolute -right-16 -top-20 h-56 w-56 rounded-full border border-white/10"
              />
              <div
                aria-hidden="true"
                className="pointer-events-none absolute -bottom-24 -left-16 h-64 w-64 rounded-full bg-white/5 blur-2xl"
              />

              <div className="relative">
                <p className="eyebrow text-cream/60">Pedir cita</p>
                <h2 className="mt-3 max-w-md font-display text-3xl leading-[1.08] tracking-[-0.02em] text-white sm:text-4xl">
                  Reserva tu cita en menos de un minuto.
                </h2>
                <p className="mt-4 max-w-md text-sm leading-relaxed text-cream/70">
                  Elige día y hora, cuéntanos qué necesitas y te confirmamos por
                  WhatsApp. Si prefieres hablar con alguien, estamos al otro
                  lado.
                </p>

                <div className="mt-8 space-y-3">
                  <a
                    href={whatsappHref}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="group flex items-center gap-3 rounded-2xl border border-white/10 bg-white/5 p-3.5 transition-colors hover:bg-white/10"
                  >
                    <span className="grid h-10 w-10 shrink-0 place-items-center rounded-xl bg-[#25D366]/15 text-[#25D366]">
                      <WhatsAppIcon className="h-5 w-5" />
                    </span>
                    <span className="min-w-0">
                      <span className="block text-[10px] font-semibold uppercase tracking-[0.18em] text-cream/50">
                        WhatsApp
                      </span>
                      <span className="block truncate text-sm font-semibold text-cream">
                        {site.whatsapp}
                      </span>
                    </span>
                    <Icon
                      name="arrow"
                      className="ml-auto h-4 w-4 shrink-0 text-cream/40 transition-transform group-hover:translate-x-0.5"
                    />
                  </a>

                  <a
                    href={site.phoneHref}
                    className="group flex items-center gap-3 rounded-2xl border border-white/10 bg-white/5 p-3.5 transition-colors hover:bg-white/10"
                  >
                    <span className="grid h-10 w-10 shrink-0 place-items-center rounded-xl bg-white/10 text-cream">
                      <Icon name="phone" className="h-5 w-5" />
                    </span>
                    <span className="min-w-0">
                      <span className="block text-[10px] font-semibold uppercase tracking-[0.18em] text-cream/50">
                        Teléfono
                      </span>
                      <span className="block truncate text-sm font-semibold text-cream">
                        {site.phone}
                      </span>
                    </span>
                    <Icon
                      name="arrow"
                      className="ml-auto h-4 w-4 shrink-0 text-cream/40 transition-transform group-hover:translate-x-0.5"
                    />
                  </a>

                  <a
                    href={site.mapsUrl}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="group flex items-center gap-3 rounded-2xl border border-white/10 bg-white/5 p-3.5 transition-colors hover:bg-white/10"
                  >
                    <span className="grid h-10 w-10 shrink-0 place-items-center rounded-xl bg-white/10 text-cream">
                      <Icon name="pin" className="h-5 w-5" />
                    </span>
                    <span className="min-w-0">
                      <span className="block text-[10px] font-semibold uppercase tracking-[0.18em] text-cream/50">
                        Dirección
                      </span>
                      <span className="block text-sm font-semibold leading-snug text-cream">
                        {site.address}
                      </span>
                    </span>
                  </a>
                </div>

                <div className="mt-8 border-t border-white/10 pt-6">
                  <p className="text-[10px] font-semibold uppercase tracking-[0.2em] text-cream/50">
                    Horario
                  </p>
                  <dl className="mt-3 space-y-2 text-sm">
                    {site.hours.map((item) => (
                      <div
                        key={item.days}
                        className="flex justify-between gap-6"
                      >
                        <dt className="text-cream/65">{item.days}</dt>
                        <dd className="font-medium text-cream">{item.time}</dd>
                      </div>
                    ))}
                  </dl>
                </div>

                <p className="mt-6 flex items-start gap-2 text-xs leading-relaxed text-cream/55">
                  <Icon name="clock" className="mt-0.5 h-3.5 w-3.5 shrink-0" />
                  Respondemos en horario laboral, normalmente en menos de una
                  hora.
                </p>
              </div>
            </div>

            <div className="bg-cream p-3 sm:p-5 lg:p-7">
              <AppointmentForm />
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
