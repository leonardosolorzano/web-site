import type { Metadata, Viewport } from "next";
import type { ReactNode } from "react";
import { Fraunces, Manrope } from "next/font/google";
import "./globals.css";

const manrope = Manrope({
  subsets: ["latin"],
  variable: "--font-manrope",
  display: "swap",
});

const fraunces = Fraunces({
  subsets: ["latin"],
  variable: "--font-fraunces",
  display: "swap",
});

const siteUrl = "https://dentalaurea.ec";
const title = "Clínica Dental Aurea | Odontología moderna en Guayaquil";
const description =
  "Clínica dental en Puerto Santa Ana, Guayaquil. Implantología, ortodoncia, estética dental y odontopediatría con trato cercano y tecnología 3D. Primera visita gratuita.";

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title,
  description,
  keywords: [
    "clínica dental Guayaquil",
    "dentista Puerto Santa Ana",
    "implantes dentales Guayaquil",
    "ortodoncia invisible Guayaquil",
    "estética dental",
    "odontopediatría",
  ],
  authors: [{ name: "Clínica Dental Aurea" }],
  alternates: {
    canonical: "/",
  },
  openGraph: {
    type: "website",
    locale: "es_EC",
    url: siteUrl,
    siteName: "Clínica Dental Aurea",
    title,
    description,
    images: [
      {
        url: "/images/hero-clinic.jpg",
        alt: "Interior de la Clínica Dental Aurea en Guayaquil",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title,
    description,
    images: ["/images/hero-clinic.jpg"],
  },
  robots: {
    index: true,
    follow: true,
  },
};

export const viewport: Viewport = {
  themeColor: "#083f34",
  colorScheme: "light",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="es" className={`${manrope.variable} ${fraunces.variable}`}>
      <body>{children}</body>
    </html>
  );
}
