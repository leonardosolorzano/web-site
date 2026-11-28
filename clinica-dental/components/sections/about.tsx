import Image from "next/image";
import { Icon } from "@/components/icons";
import { values } from "@/lib/site";

export function About() {
  return (
    <section id="clinica" className="scroll-mt-28 py-20 sm:py-24">
      <div className="container-page grid gap-14 lg:grid-cols-2 lg:items-center lg:gap-20">
        <div className="relative mx-auto w-full max-w-lg lg:max-w-none">
          <div
            aria-hidden="true"
            className="absolute -left-4 -top-4 h-24 w-24 rounded-full border border-brand/15"
          />
          <div className="relative aspect-[4/5] overflow-hidden rounded-[2.25rem] border border-white/70 shadow-soft">
            <Image
              src="/images/clinic-interior.jpg"
              alt="Sala de tratamiento luminosa de la clínica dental"
              fill
              sizes="(max-width: 1024px) 100vw, 45vw"
              className="object-cover"
            />
          </div>

          <div className="absolute -bottom-8 -right-2 hidden w-44 overflow-hidden rounded-[1.5rem] border-4 border-cream shadow-card sm:block lg:-right-6">
            <Image
              src="/images/tools.jpg"
              alt="Instrumental dental esterilizado y listo para la consulta"
              width={480}
              height={480}
              sizes="176px"
              className="aspect-square object-cover"
            />
          </div>

          <div className="absolute left-4 top-4 rounded-2xl border border-white/70 bg-white/90 px-4 py-3 shadow-card backdrop-blur">
            <p className="font-display text-2xl font-semibold text-brand">15+</p>
            <p className="text-[9px] font-semibold uppercase tracking-[0.18em] text-ink-soft">
              años de experiencia
            </p>
          </div>
        </div>

        <div>
          <p className="eyebrow">La clínica</p>
          <h2 className="mt-3 font-display text-3xl leading-[1.08] tracking-[-0.025em] text-ink sm:text-4xl lg:text-[2.9rem]">
            Tecnología de última generación, trato de barrio.
          </h2>
          <p className="mt-5 text-[0.98rem] leading-relaxed text-ink-soft">
            Un espacio luminoso en pleno Puerto Santa Ana, junto al río Guayas,
            pensado para que vengas sin prisa y te vayas con una sonrisa más
            sana. Aquí cada tratamiento empieza por escucharte.
          </p>

          <ul className="mt-7 grid gap-3 sm:grid-cols-2">
            {values.map((value) => (
              <li key={value} className="flex items-start gap-2.5">
                <span className="mt-0.5 grid h-5 w-5 shrink-0 place-items-center rounded-full bg-brand-soft text-brand">
                  <Icon name="check" className="h-3 w-3" />
                </span>
                <span className="text-sm leading-relaxed text-ink-soft">
                  {value}
                </span>
              </li>
            ))}
          </ul>

          <blockquote className="mt-8 border-l-2 border-coral pl-4">
            <p className="font-display text-lg italic leading-relaxed text-ink">
              “La mejor tecnología no sirve de nada sin una buena conversación.”
            </p>
            <footer className="mt-1.5 text-xs text-ink-soft">
              Dra. Elena Aranda · Directora médica
            </footer>
          </blockquote>

          <div className="mt-8 flex flex-wrap items-center gap-4">
            <a href="#cita" className="btn btn-primary">
              Conócenos en persona
              <Icon name="arrow" className="h-4 w-4" />
            </a>
            <span className="flex items-center gap-1.5 text-xs text-ink-soft">
              <Icon name="pin" className="h-3.5 w-3.5" />
              Puerto Santa Ana · Guayaquil
            </span>
          </div>
        </div>
      </div>
    </section>
  );
}
