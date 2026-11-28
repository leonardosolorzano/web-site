import { SiteHeader } from "@/components/site-header";
import { SiteFooter } from "@/components/site-footer";
import { WhatsAppButton } from "@/components/whatsapp-button";
import { Hero } from "@/components/sections/hero";
import { Services } from "@/components/sections/services";
import { About } from "@/components/sections/about";
import { Booking } from "@/components/sections/booking";
import { Location } from "@/components/sections/location";
import { site } from "@/lib/site";

const jsonLd = {
  "@context": "https://schema.org",
  "@type": "Dentist",
  name: site.fullName,
  description: site.description,
  url: "https://dentalaurea.ec",
  telephone: site.phone,
  email: site.email,
  priceRange: "$$",
  image: "https://dentalaurea.ec/images/hero-clinic.jpg",
  address: {
    "@type": "PostalAddress",
    streetAddress: "Av. Numa Pompilio Llona, Puerto Santa Ana",
    addressLocality: "Guayaquil",
    addressRegion: "Guayas",
    postalCode: "090306",
    addressCountry: "EC",
  },
  geo: {
    "@type": "GeoCoordinates",
    latitude: -2.180503,
    longitude: -79.8743266,
  },
  areaServed: {
    "@type": "City",
    name: "Guayaquil",
  },
  openingHoursSpecification: [
    {
      "@type": "OpeningHoursSpecification",
      dayOfWeek: [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
      ],
      opens: "09:00",
      closes: "20:00",
    },
    {
      "@type": "OpeningHoursSpecification",
      dayOfWeek: "Saturday",
      opens: "09:00",
      closes: "14:00",
    },
  ],
};

export default function Home() {
  return (
    <>
      <a
        href="#contenido"
        className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[60] focus:rounded-full focus:bg-brand focus:px-4 focus:py-2 focus:text-sm focus:font-semibold focus:text-white"
      >
        Saltar al contenido
      </a>

      <SiteHeader />

      <main id="contenido">
        <Hero />
        <Services />
        <About />
        <Booking />
        <Location />
      </main>

      <SiteFooter />
      <WhatsAppButton />

      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />
    </>
  );
}
