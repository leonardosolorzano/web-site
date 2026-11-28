import { Icon } from "@/components/icons";
import { treatments } from "@/lib/site";

export function Services() {
  return (
    <section
      id="tratamientos"
      className="scroll-mt-28 border-y border-line/70 bg-white/60 py-20 sm:py-24"
    >
      <div className="container-page">
        <div className="grid gap-6 lg:grid-cols-[1fr_0.8fr] lg:items-end">
          <div>
            <p className="eyebrow">Tratamientos</p>
            <h2 className="mt-3 max-w-2xl font-display text-3xl leading-[1.08] tracking-[-0.025em] text-ink sm:text-4xl lg:text-[2.9rem]">
              Todo lo que tu sonrisa necesita, en un solo lugar.
            </h2>
          </div>
          <p className="max-w-md text-sm leading-relaxed text-ink-soft lg:justify-self-end">
            Trabajamos con un plan claro desde la primera visita: te explicamos
            qué necesitas, cuánto cuesta y cuánto tarda, sin compromiso.
          </p>
        </div>

        <div className="mt-10 grid gap-4 sm:grid-cols-2 lg:grid-cols-3 lg:gap-5">
          {treatments.map((treatment) => (
            <article
              key={treatment.title}
              className="group flex flex-col rounded-[1.6rem] border border-line bg-white p-6 transition-all duration-300 hover:-translate-y-1 hover:border-brand/25 hover:shadow-card"
            >
              <span className="grid h-12 w-12 place-items-center rounded-2xl bg-brand-soft text-brand transition-colors duration-300 group-hover:bg-brand group-hover:text-white">
                <Icon name={treatment.icon} className="h-6 w-6" />
              </span>
              <h3 className="mt-5 font-display text-xl font-semibold text-ink">
                {treatment.title}
              </h3>
              <p className="mt-2 flex-1 text-sm leading-relaxed text-ink-soft">
                {treatment.description}
              </p>
              <a href="#cita" className="link-arrow mt-5">
                Pedir cita
                <Icon name="arrow" className="h-3.5 w-3.5" />
              </a>
            </article>
          ))}
        </div>

        <div className="mt-10 flex flex-col items-start justify-between gap-4 rounded-[1.6rem] border border-brand/15 bg-brand-soft/60 px-6 py-5 sm:flex-row sm:items-center sm:px-8">
          <p className="text-sm leading-relaxed text-brand-dark">
            <span className="font-semibold">¿No sabes qué necesitas?</span> En la
            primera visita te revisamos y te orientamos sin compromiso.
          </p>
          <a href="#cita" className="btn btn-primary shrink-0">
            Reservar primera visita
            <Icon name="arrow" className="h-4 w-4" />
          </a>
        </div>
      </div>
    </section>
  );
}
