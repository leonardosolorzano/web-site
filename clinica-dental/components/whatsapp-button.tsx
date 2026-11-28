"use client";

import { useEffect, useState } from "react";
import { WhatsAppIcon } from "@/components/icons";
import { whatsappHref } from "@/lib/site";

export function WhatsAppButton() {
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const onScroll = () => setVisible(window.scrollY > 420);

    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });

    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <aside
      aria-label="Contacto rápido por WhatsApp"
      className={`group fixed bottom-5 right-5 z-50 flex flex-row-reverse items-center gap-3 transition-all duration-300 sm:bottom-6 sm:right-6 ${
        visible
          ? "pointer-events-auto translate-y-0 scale-100 opacity-100"
          : "pointer-events-none translate-y-4 scale-90 opacity-0"
      }`}
    >
      <a
        href={whatsappHref}
        target="_blank"
        rel="noopener noreferrer"
        aria-label="Escríbenos por WhatsApp"
        aria-hidden={!visible}
        tabIndex={visible ? 0 : -1}
        className="relative grid h-14 w-14 place-items-center rounded-full bg-[#25D366] text-white shadow-[0_16px_35px_-14px_rgba(37,211,102,0.85)] transition-transform duration-200 hover:scale-105 focus-visible:scale-105"
      >
        <span
          aria-hidden="true"
          className="absolute inset-0 -z-10 animate-[ping_2.6s_cubic-bezier(0,0,0.2,1)_infinite] rounded-full bg-[#25D366]/35"
        />
        <WhatsAppIcon className="h-7 w-7" />
      </a>

      <span
        aria-hidden="true"
        className="pointer-events-none hidden translate-x-2 rounded-full border border-line bg-white px-4 py-2 text-xs font-semibold text-ink opacity-0 shadow-card transition-all duration-200 group-hover:translate-x-0 group-hover:opacity-100 sm:block"
      >
        ¿Hablamos?
      </span>
    </aside>
  );
}
