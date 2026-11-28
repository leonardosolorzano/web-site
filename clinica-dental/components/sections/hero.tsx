import Image from "next/image";
import { GoogleIcon, Icon, StarIcon } from "@/components/icons";
import { stats } from "@/lib/site";

export function Hero() {
  return (
    <section
      id="inicio"
      className="relative scroll-mt-28 overflow-hidden pt-12 pb-16 sm:pt-16 lg:pt-20 lg:pb-24"
    >
      <div
        aria-hidden="true"
        className="pointer-events-none absolute -top-24 right-[-10rem] h-[34rem] w-[34rem] rounded-full bg-brand-soft/80 blur-3xl"
      />
      <div
        aria-hidden="true"
        className="pointer-events-none absolute bottom-0 left-[-12rem] h-80 w-80 rounded-full bg-sand blur-3xl"
      />

      <div className="container-page relative">
        <div className="grid items-center gap-14 lg:grid-cols-[1.02fr_0.98fr] lg:gap-16">
          <div className="animate-fade-up">
            <p className="inline-flex items-center gap-2 rounded-full border border-brand/15 bg-white/70 px-3.5 py-1.5 text-[11px] font-semibold tracking-wide text-brand-dark backdrop-blur">
              <span className="relative flex h-2 w-2">
                <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-coral opacity-60" />
                <span className="relative inline-flex h-2 w-2 rounded-full bg-coral" />
              </span>
              Nueva sede en Puerto Santa Ana
            </p>

            <h1 className="mt-6 font-display text-[2.85rem] leading-[1.02] tracking-[-0.035em] text-ink sm:text-6xl lg:text-[4.1rem]">
              Una sonrisa{" "}
              <span className="relative inline-block italic text-brand">
                sana
                <svg
                  aria-hidden="true"
                  viewBox="0 0 200 18"
                  className="absolute -bottom-2 left-0 h-3 w-full text-coral/70"
                  preserveAspectRatio="none"
                >
                  <path
                    d="M3 12c38-8 78-9 118-5 24 2 47 5 76 2"
                    fill="none"
                    stroke="currentColor"
                    strokeWidth="5"
                    strokeLinecap="round"
                  />
                </svg>
              </span>{" "}
              empieza con una buena visita.
            </h1>

            <p className="mt-6 max-w-xl text-[1.02rem] leading-relaxed text-ink-soft sm:text-lg">
              Odontología moderna y cercana en el corazón de Puerto Santa Ana.
              Diagnóstico digital, tratamientos sin dolor y un equipo que
              escucha antes de actuar.
            </p>

            <div className="mt-8 flex flex-col gap-3 sm:flex-row">
              <a href="#cita" className="btn btn-primary">
                Reservar cita
                <Icon name="arrow" className="h-4 w-4" />
              </a>
              <a href="#tratamientos" className="btn btn-secondary">
                Ver tratamientos
              </a>
            </div>

            <div className="mt-8 flex flex-wrap items-center gap-x-6 gap-y-3 text-xs text-ink-soft">
              <span className="flex items-center gap-2">
                <GoogleIcon className="h-4 w-4 text-[#4285F4]" />
                <span className="flex items-center gap-0.5 text-gold">
                  {Array.from({ length: 5 }).map((_, index) => (
                    <StarIcon key={index} className="h-3.5 w-3.5" />
                  ))}
                </span>
                <span className="font-semibold text-ink">4,9</span>
                <span>· 120+ reseñas</span>
              </span>
              <span className="hidden h-4 w-px bg-line sm:block" />
              <span className="flex items-center gap-1.5">
                <Icon name="check" className="h-4 w-4 text-brand" />
                Primera visita gratuita
              </span>
            </div>
          </div>

          <div className="relative mx-auto w-full max-w-lg animate-fade-up [animation-delay:120ms] lg:max-w-none">
            <div
              aria-hidden="true"
              className="absolute -inset-3 rotate-2 rounded-[3rem] border border-brand/10 bg-brand-soft/60"
            />

            <div className="relative aspect-[4/5] overflow-hidden rounded-[2.5rem] border border-white/80 shadow-soft sm:aspect-[5/5.4]">
              <Image
                src="/images/hero-clinic.jpg"
                alt="Interior luminoso de Clínica Dental Aurea en Puerto Santa Ana"
                fill
                priority
                sizes="(max-width: 1024px) 100vw, 45vw"
                className="object-cover"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-brand-dark/35 via-transparent to-transparent" />
            </div>

            <div className="absolute -bottom-7 -left-3 w-36 overflow-hidden rounded-[1.5rem] border-4 border-cream shadow-card sm:-left-7 sm:w-44">
              <Image
                src="/images/dentist-patient.jpg"
                alt="Odontóloga atendiendo a una paciente con trato cercano"
                width={480}
                height={480}
                sizes="(max-width: 640px) 144px, 176px"
                className="aspect-square object-cover"
              />
            </div>

            <div className="absolute top-5 right-3 rounded-2xl border border-white/70 bg-white/90 px-4 py-3 shadow-card backdrop-blur sm:right-5">
              <p className="flex items-center gap-2 text-xs font-semibold text-ink">
                <span className="relative flex h-2.5 w-2.5">
                  <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-emerald-400 opacity-75" />
                  <span className="relative inline-flex h-2.5 w-2.5 rounded-full bg-emerald-500" />
                </span>
                Agenda abierta
              </p>
              <p className="mt-1 text-[11px] text-ink-soft">
                Hoy · 3 horarios libres
              </p>
            </div>

            <div className="absolute -right-4 bottom-28 hidden rotate-3 rounded-2xl bg-brand-dark px-4 py-3 text-cream shadow-soft xl:block">
              <p className="text-[10px] font-semibold uppercase tracking-[0.2em] text-cream/60">
                Sin prisas
              </p>
              <p className="mt-1 font-display text-sm">Tu tiempo importa</p>
            </div>
          </div>
        </div>

        <div className="mt-16 grid grid-cols-2 gap-px overflow-hidden rounded-[1.75rem] border border-line bg-line sm:mt-20 sm:grid-cols-4">
          {stats.map((stat) => (
            <div
              key={stat.label}
              className="bg-white/80 px-4 py-6 text-center backdrop-blur sm:px-6 sm:py-7"
            >
              <p className="font-display text-3xl font-semibold tracking-tight text-brand sm:text-4xl">
                {stat.value}
              </p>
              <p className="mt-1.5 text-[11px] leading-snug text-ink-soft sm:text-xs">
                {stat.label}
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
