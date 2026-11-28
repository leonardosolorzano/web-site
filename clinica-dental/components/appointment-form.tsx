"use client";

import { useEffect, useRef, useState, type FormEvent } from "react";
import { Icon, WhatsAppIcon } from "@/components/icons";
import { site, timeSlots, treatments } from "@/lib/site";

type FormValues = {
  name: string;
  phone: string;
  email: string;
  treatment: string;
  date: string;
  time: string;
  message: string;
  consent: boolean;
};

type FieldErrors = Partial<Record<keyof FormValues, string>>;

const initialValues: FormValues = {
  name: "",
  phone: "",
  email: "",
  treatment: "",
  date: "",
  time: "",
  message: "",
  consent: false,
};

function todayISO() {
  const now = new Date();
  const offset = now.getTimezoneOffset() * 60_000;
  return new Date(now.getTime() - offset).toISOString().slice(0, 10);
}

function formatDate(value: string) {
  return new Date(`${value}T12:00:00`).toLocaleDateString("es-EC", {
    weekday: "long",
    day: "numeric",
    month: "long",
    year: "numeric",
  });
}

function dayOfDate(value: string) {
  return new Date(`${value}T12:00:00`).getDay();
}

function slotsForDate(value: string): readonly string[] {
  if (!value) return timeSlots;

  const day = dayOfDate(value);
  if (day === 0) return [];
  if (day === 6) {
    return timeSlots.filter((slot) => Number(slot.slice(0, 2)) < 14);
  }

  return timeSlots;
}

function validate(values: FormValues): FieldErrors {
  const errors: FieldErrors = {};
  const phoneDigits = values.phone.replace(/\D/g, "");

  if (values.name.trim().length < 2) {
    errors.name = "Escribe tu nombre completo.";
  }

  if (phoneDigits.length < 7) {
    errors.phone = "Escribe un teléfono válido.";
  }

  if (
    values.email.trim() &&
    !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(values.email.trim())
  ) {
    errors.email = "Revisa el correo electrónico.";
  }

  if (!values.treatment) {
    errors.treatment = "Elige un tratamiento.";
  }

  if (!values.date) {
    errors.date = "Elige una fecha.";
  } else if (values.date < todayISO()) {
    errors.date = "La fecha no puede ser anterior a hoy.";
  } else if (dayOfDate(values.date) === 0) {
    errors.date = "Los domingos no atendemos. Elige de lunes a sábado.";
  }

  if (!values.time) {
    errors.time = "Elige una hora.";
  } else if (!slotsForDate(values.date).includes(values.time)) {
    errors.time = "Elige una hora dentro del horario de atención.";
  }

  if (!values.consent) {
    errors.consent = "Necesitamos tu consentimiento para contactarte.";
  }

  return errors;
}

function buildWhatsAppUrl(values: FormValues) {
  const lines = [
    `Hola, quiero pedir cita en ${site.fullName}.`,
    "",
    `Nombre: ${values.name.trim()}`,
    `Teléfono: ${values.phone.trim()}`,
    values.email.trim() ? `Correo: ${values.email.trim()}` : "",
    `Tratamiento: ${values.treatment}`,
    `Fecha: ${formatDate(values.date)}`,
    `Hora: ${values.time}`,
    values.message.trim() ? `Comentario: ${values.message.trim()}` : "",
  ].filter(Boolean);

  return `https://wa.me/${site.whatsappNumber}?text=${encodeURIComponent(
    lines.join("\n"),
  )}`;
}

export function AppointmentForm() {
  const [values, setValues] = useState<FormValues>(initialValues);
  const [errors, setErrors] = useState<FieldErrors>({});
  const [summary, setSummary] = useState<FormValues | null>(null);
  const [waUrl, setWaUrl] = useState("");
  const dateInputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (dateInputRef.current) {
      dateInputRef.current.min = todayISO();
    }
  }, [summary]);

  const availableSlots = slotsForDate(values.date);
  const closedSunday = Boolean(values.date) && dayOfDate(values.date) === 0;

  function update<K extends keyof FormValues>(key: K, value: FormValues[K]) {
    setValues((previous) => ({ ...previous, [key]: value }));

    setErrors((previous) => {
      if (!previous[key]) return previous;
      const next = { ...previous };
      delete next[key];
      return next;
    });
  }

  function updateDate(value: string) {
    setValues((previous) => {
      const allowed = slotsForDate(value);

      return {
        ...previous,
        date: value,
        time:
          previous.time && !allowed.includes(previous.time)
            ? ""
            : previous.time,
      };
    });

    setErrors((previous) => {
      const next = { ...previous };
      delete next.date;
      delete next.time;
      return next;
    });
  }

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    const nextErrors = validate(values);
    setErrors(nextErrors);

    if (Object.keys(nextErrors).length > 0) {
      const firstField = Object.keys(nextErrors)[0];
      document.getElementById(`field-${firstField}`)?.focus();
      return;
    }

    const url = buildWhatsAppUrl(values);
    setWaUrl(url);
    setSummary(values);
    window.open(url, "_blank", "noopener,noreferrer");
  }

  function resetForm() {
    setValues(initialValues);
    setErrors({});
    setSummary(null);
    setWaUrl("");
  }

  if (summary) {
    return (
      <div
        role="status"
        className="animate-fade-up rounded-[1.75rem] border border-brand/15 bg-white p-6 shadow-card sm:p-8"
      >
        <span className="mx-auto grid h-14 w-14 place-items-center rounded-full bg-brand-soft text-brand">
          <Icon name="check" className="h-7 w-7" />
        </span>

        <h3 className="mt-5 text-center font-display text-2xl font-semibold text-ink">
          Solicitud preparada
        </h3>
        <p className="mx-auto mt-2 max-w-sm text-center text-sm leading-relaxed text-ink-soft">
          Abrimos WhatsApp con tus datos para que confirmes la cita. Si la
          ventana no se abrió, usa el botón de abajo.
        </p>

        <dl className="mt-5 space-y-2 rounded-2xl bg-cream p-4 text-sm">
          <div className="flex justify-between gap-4">
            <dt className="text-ink-soft">Nombre</dt>
            <dd className="text-right font-medium">{summary.name}</dd>
          </div>
          <div className="flex justify-between gap-4">
            <dt className="text-ink-soft">Tratamiento</dt>
            <dd className="text-right font-medium">{summary.treatment}</dd>
          </div>
          <div className="flex justify-between gap-4">
            <dt className="text-ink-soft">Fecha</dt>
            <dd className="text-right font-medium capitalize">
              {formatDate(summary.date)}
            </dd>
          </div>
          <div className="flex justify-between gap-4">
            <dt className="text-ink-soft">Hora</dt>
            <dd className="text-right font-medium">{summary.time}</dd>
          </div>
        </dl>

        <div className="mt-5 flex flex-col gap-2 sm:flex-row">
          <a
            href={waUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn-primary flex-1"
          >
            <WhatsAppIcon className="h-4 w-4" />
            Abrir WhatsApp
          </a>
          <button
            type="button"
            onClick={resetForm}
            className="btn btn-secondary flex-1"
          >
            Nueva solicitud
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="rounded-[1.75rem] border border-line bg-white p-5 shadow-card sm:p-7">
      <div className="mb-5">
        <p className="eyebrow">Cita online</p>
        <h3 className="mt-2 font-display text-2xl font-semibold text-ink">
          Agenda tu visita
        </h3>
        <p className="mt-1.5 text-sm text-ink-soft">
          Completa tus datos y te confirmamos por WhatsApp.
        </p>
      </div>

      <form onSubmit={handleSubmit} noValidate className="space-y-4">
        <div className="grid gap-4 sm:grid-cols-2">
          <div>
            <label
              htmlFor="field-name"
              className="mb-1.5 block text-xs font-semibold text-ink"
            >
              Nombre y apellido <span className="text-coral">*</span>
            </label>
            <input
              id="field-name"
              name="name"
              type="text"
              autoComplete="name"
              placeholder="María Fernández"
              value={values.name}
              onChange={(event) => update("name", event.target.value)}
              aria-invalid={Boolean(errors.name)}
              aria-describedby={errors.name ? "error-name" : undefined}
              className="field"
            />
            {errors.name ? (
              <p id="error-name" className="mt-1 text-xs text-[#b4472f]">
                {errors.name}
              </p>
            ) : null}
          </div>

          <div>
            <label
              htmlFor="field-phone"
              className="mb-1.5 block text-xs font-semibold text-ink"
            >
              Teléfono <span className="text-coral">*</span>
            </label>
            <input
              id="field-phone"
              name="phone"
              type="tel"
              inputMode="tel"
              autoComplete="tel"
              placeholder="+593 99 000 0000"
              value={values.phone}
              onChange={(event) => update("phone", event.target.value)}
              aria-invalid={Boolean(errors.phone)}
              aria-describedby={errors.phone ? "error-phone" : undefined}
              className="field"
            />
            {errors.phone ? (
              <p id="error-phone" className="mt-1 text-xs text-[#b4472f]">
                {errors.phone}
              </p>
            ) : null}
          </div>
        </div>

        <div className="grid gap-4 sm:grid-cols-2">
          <div>
            <label
              htmlFor="field-email"
              className="mb-1.5 block text-xs font-semibold text-ink"
            >
              Correo electrónico
            </label>
            <input
              id="field-email"
              name="email"
              type="email"
              autoComplete="email"
              placeholder="maria@correo.com"
              value={values.email}
              onChange={(event) => update("email", event.target.value)}
              aria-invalid={Boolean(errors.email)}
              aria-describedby={errors.email ? "error-email" : undefined}
              className="field"
            />
            {errors.email ? (
              <p id="error-email" className="mt-1 text-xs text-[#b4472f]">
                {errors.email}
              </p>
            ) : null}
          </div>

          <div>
            <label
              htmlFor="field-treatment"
              className="mb-1.5 block text-xs font-semibold text-ink"
            >
              Tratamiento <span className="text-coral">*</span>
            </label>
            <div className="relative">
              <select
                id="field-treatment"
                name="treatment"
                value={values.treatment}
                onChange={(event) => update("treatment", event.target.value)}
                aria-invalid={Boolean(errors.treatment)}
                aria-describedby={
                  errors.treatment ? "error-treatment" : undefined
                }
                className="field appearance-none pr-10"
              >
                <option value="">Elige una opción</option>
                {treatments.map((treatment) => (
                  <option key={treatment.title} value={treatment.title}>
                    {treatment.title}
                  </option>
                ))}
                <option value="Primera visita / revisión">
                  Primera visita / revisión
                </option>
              </select>
              <Icon
                name="chevron"
                className="pointer-events-none absolute right-3.5 top-1/2 h-4 w-4 -translate-y-1/2 text-ink-soft"
              />
            </div>
            {errors.treatment ? (
              <p id="error-treatment" className="mt-1 text-xs text-[#b4472f]">
                {errors.treatment}
              </p>
            ) : null}
          </div>
        </div>

        <div className="grid gap-4 sm:grid-cols-2">
          <div>
            <label
              htmlFor="field-date"
              className="mb-1.5 block text-xs font-semibold text-ink"
            >
              Fecha <span className="text-coral">*</span>
            </label>
            <div className="relative">
              <input
                id="field-date"
                name="date"
                type="date"
                ref={dateInputRef}
                value={values.date}
                onChange={(event) => updateDate(event.target.value)}
                aria-invalid={Boolean(errors.date)}
                aria-describedby={
                  errors.date
                    ? "error-date"
                    : closedSunday
                      ? "hint-date"
                      : undefined
                }
                className="field pr-10"
              />
              <Icon
                name="calendar"
                className="pointer-events-none absolute right-3.5 top-1/2 h-4 w-4 -translate-y-1/2 text-ink-soft"
              />
            </div>
            {errors.date ? (
              <p id="error-date" className="mt-1 text-xs text-[#b4472f]">
                {errors.date}
              </p>
            ) : closedSunday ? (
              <p id="hint-date" className="mt-1 text-xs text-[#b4472f]">
                Los domingos permanecemos cerrados.
              </p>
            ) : null}
          </div>

          <div>
            <label
              htmlFor="field-time"
              className="mb-1.5 block text-xs font-semibold text-ink"
            >
              Hora <span className="text-coral">*</span>
            </label>
            <div className="relative">
              <select
                id="field-time"
                name="time"
                value={values.time}
                onChange={(event) => update("time", event.target.value)}
                aria-invalid={Boolean(errors.time)}
                aria-describedby={errors.time ? "error-time" : undefined}
                className="field appearance-none pr-10"
              >
                <option value="">
                  {closedSunday ? "Cerrado ese día" : "Elige una hora"}
                </option>
                {availableSlots.map((slot) => (
                  <option key={slot} value={slot}>
                    {slot}
                  </option>
                ))}
              </select>
              <Icon
                name="chevron"
                className="pointer-events-none absolute right-3.5 top-1/2 h-4 w-4 -translate-y-1/2 text-ink-soft"
              />
            </div>
            {errors.time ? (
              <p id="error-time" className="mt-1 text-xs text-[#b4472f]">
                {errors.time}
              </p>
            ) : null}
          </div>
        </div>

        <div>
          <label
            htmlFor="field-message"
            className="mb-1.5 block text-xs font-semibold text-ink"
          >
            ¿Algo que debamos saber?
          </label>
          <textarea
            id="field-message"
            name="message"
            rows={3}
            placeholder="Cuéntanos brevemente el motivo de tu visita."
            value={values.message}
            onChange={(event) => update("message", event.target.value)}
            className="field resize-none"
          />
        </div>

        <div>
          <label
            htmlFor="field-consent"
            className="flex items-start gap-2.5 text-xs leading-relaxed text-ink-soft"
          >
            <input
              id="field-consent"
              name="consent"
              type="checkbox"
              checked={values.consent}
              onChange={(event) => update("consent", event.target.checked)}
              aria-invalid={Boolean(errors.consent)}
              aria-describedby={errors.consent ? "error-consent" : undefined}
              className="mt-0.5 h-4 w-4 shrink-0 accent-[#0d5c4b]"
            />
            <span>
              Acepto que la clínica me contacte para gestionar esta cita.
            </span>
          </label>
          {errors.consent ? (
            <p id="error-consent" className="mt-1 text-xs text-[#b4472f]">
              {errors.consent}
            </p>
          ) : null}
        </div>

        <button type="submit" className="btn btn-primary w-full">
          <WhatsAppIcon className="h-4 w-4" />
          Solicitar cita por WhatsApp
        </button>

        <p className="text-center text-[11px] leading-relaxed text-ink-soft">
          Al enviar se abrirá WhatsApp con tus datos. No guardamos información
          en esta web.
        </p>
      </form>
    </div>
  );
}
