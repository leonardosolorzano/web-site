"use client";

import { useEffect, useState } from "react";
import { Icon } from "@/components/icons";
import { nav, site } from "@/lib/site";

export function SiteHeader() {
  const [open, setOpen] = useState(false);
  const [active, setActive] = useState<string>(nav[0].href);
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 16);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });

    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  useEffect(() => {
    const sections = nav
      .map((item) => document.querySelector<HTMLElement>(item.href))
      .filter((section): section is HTMLElement => Boolean(section));

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            setActive(`#${entry.target.id}`);
          }
        });
      },
      { rootMargin: "-35% 0px -55% 0px", threshold: 0 },
    );

    sections.forEach((section) => observer.observe(section));

    return () => observer.disconnect();
  }, []);

  return (
    <>
      <aside
        aria-label="Información de contacto"
        className="bg-brand-dark text-cream/75"
      >
        <div className="container-page flex h-9 items-center justify-between gap-4 text-[11px] tracking-wide">
          <p className="flex min-w-0 items-center gap-1.5">
            <Icon name="pin" className="h-3.5 w-3.5 shrink-0" />
            <span className="truncate">{site.addressShort}</span>
          </p>

          <div className="hidden items-center gap-5 sm:flex">
            <span className="flex items-center gap-1.5">
              <Icon name="clock" className="h-3.5 w-3.5" />
              Lun–Vie 9:00–20:00
            </span>
            <a
              href={site.phoneHref}
              className="flex items-center gap-1.5 transition-colors hover:text-white"
            >
              <Icon name="phone" className="h-3.5 w-3.5" />
              {site.phone}
            </a>
          </div>

          <a
            href={site.phoneHref}
            className="flex items-center gap-1.5 transition-colors hover:text-white sm:hidden"
            aria-label={`Llamar al ${site.phone}`}
          >
            <Icon name="phone" className="h-3.5 w-3.5" />
            Llamar
          </a>
        </div>
      </aside>

      <header
        className={`sticky top-0 z-40 border-b border-line/80 bg-cream/85 backdrop-blur-xl transition-shadow duration-300 ${
          scrolled ? "shadow-[0_18px_40px_-32px_rgba(8,63,52,0.5)]" : ""
        }`}
      >
        <div className="container-page flex h-[4.5rem] items-center justify-between gap-6">
          <a
            href="#inicio"
            className="flex shrink-0 items-center gap-3"
            aria-label={`${site.fullName} · Inicio`}
          >
            <span className="grid h-11 w-11 place-items-center rounded-2xl bg-brand text-cream shadow-[0_10px_24px_-12px_rgba(13,92,75,0.8)]">
              <Icon name="tooth" className="h-6 w-6" />
            </span>
            <span className="leading-tight">
              <span className="block font-display text-xl font-semibold tracking-tight text-ink">
                {site.name}
              </span>
              <span className="block text-[9px] font-semibold uppercase tracking-[0.24em] text-ink-soft">
                Clínica dental
              </span>
            </span>
          </a>

          <nav
            aria-label="Navegación principal"
            className="hidden items-center gap-1 lg:flex"
          >
            {nav.map((item) => {
              const isActive = active === item.href;

              return (
                <a
                  key={item.href}
                  href={item.href}
                  aria-current={isActive ? "page" : undefined}
                  className={`rounded-full px-3.5 py-2 text-sm font-medium transition-colors ${
                    isActive
                      ? "bg-brand-soft/80 text-brand-dark"
                      : "text-ink-soft hover:bg-sand/80 hover:text-ink"
                  }`}
                >
                  {item.label}
                </a>
              );
            })}
          </nav>

          <div className="flex items-center gap-2">
            <a
              href="#cita"
              className="btn btn-primary hidden sm:inline-flex"
            >
              Pedir cita
              <Icon name="arrow" className="h-4 w-4" />
            </a>

            <button
              type="button"
              onClick={() => setOpen((value) => !value)}
              aria-expanded={open}
              aria-controls="mobile-menu"
              aria-label={open ? "Cerrar menú" : "Abrir menú"}
              className="grid h-11 w-11 place-items-center rounded-full border border-line bg-white/70 text-ink transition-colors hover:border-brand hover:text-brand lg:hidden"
            >
              <Icon name={open ? "close" : "menu"} className="h-5 w-5" />
            </button>
          </div>
        </div>

        {open ? (
          <div
            id="mobile-menu"
            className="animate-fade-in absolute inset-x-0 top-full border-b border-line bg-cream/95 shadow-[0_30px_60px_-30px_rgba(8,63,52,0.45)] backdrop-blur-xl lg:hidden"
          >
            <nav
              aria-label="Navegación móvil"
              className="container-page flex flex-col gap-1 py-4"
            >
              {nav.map((item) => (
                <a
                  key={item.href}
                  href={item.href}
                  onClick={() => setOpen(false)}
                  className={`rounded-xl px-4 py-3 text-sm font-semibold transition-colors ${
                    active === item.href
                      ? "bg-brand-soft text-brand-dark"
                      : "text-ink-soft hover:bg-sand/70 hover:text-ink"
                  }`}
                >
                  {item.label}
                </a>
              ))}

              <a
                href="#cita"
                onClick={() => setOpen(false)}
                className="btn btn-primary mt-2 w-full"
              >
                Pedir cita
                <Icon name="arrow" className="h-4 w-4" />
              </a>

              <div className="mt-3 flex flex-wrap items-center gap-x-5 gap-y-2 border-t border-line pt-4 text-xs text-ink-soft">
                <a
                  href={site.phoneHref}
                  className="flex items-center gap-1.5 hover:text-brand"
                >
                  <Icon name="phone" className="h-3.5 w-3.5" />
                  {site.phone}
                </a>
                <a
                  href={`mailto:${site.email}`}
                  className="flex items-center gap-1.5 hover:text-brand"
                >
                  <Icon name="mail" className="h-3.5 w-3.5" />
                  {site.email}
                </a>
              </div>
            </nav>
          </div>
        ) : null}
      </header>
    </>
  );
}
