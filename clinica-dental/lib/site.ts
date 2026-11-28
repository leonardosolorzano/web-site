export const site = {
  name: "Aurea",
  fullName: "Clínica Dental Aurea",
  tagline: "Odontología que se siente bien.",
  description:
    "Clínica dental moderna en Puerto Santa Ana, Guayaquil. Implantología, ortodoncia, estética dental y odontología general con un trato cercano y tecnología de última generación.",
  phone: "+593 4 500 1234",
  phoneHref: "tel:+59345001234",
  whatsapp: "+593 99 123 4567",
  whatsappNumber: "593991234567",
  whatsappMessage:
    "Hola, me gustaría pedir cita en Clínica Dental Aurea. ¿Me pueden ayudar?",
  email: "hola@dentalaurea.ec",
  address:
    "Av. Numa Pompilio Llona, Puerto Santa Ana, Guayaquil 090306, Ecuador",
  addressShort: "Puerto Santa Ana · Guayaquil",
  mapsUrl:
    "https://www.google.com/maps/search/?api=1&query=Av.+Numa+Pompilio+Llona%2C+Puerto+Santa+Ana%2C+Guayaquil%2C+Ecuador",
  mapsEmbed:
    "https://www.google.com/maps?q=Av.+Numa+Pompilio+Llona,+Puerto+Santa+Ana,+Guayaquil,+Ecuador&z=16&hl=es&output=embed",
  transport: "Metrovía y taxi · 10 min del centro",
  hours: [
    { days: "Lunes a viernes", time: "9:00 – 20:00" },
    { days: "Sábado", time: "9:00 – 14:00" },
    { days: "Domingo", time: "Cerrado" },
  ],
  social: {
    instagram: "https://www.instagram.com/",
    facebook: "https://www.facebook.com/",
  },
} as const;

export const whatsappHref = `https://wa.me/${site.whatsappNumber}?text=${encodeURIComponent(
  site.whatsappMessage,
)}`;

export const nav = [
  { href: "#inicio", label: "Inicio" },
  { href: "#tratamientos", label: "Tratamientos" },
  { href: "#clinica", label: "La clínica" },
  { href: "#cita", label: "Pedir cita" },
  { href: "#ubicacion", label: "Ubicación" },
] as const;

export type TreatmentIcon =
  | "implant"
  | "braces"
  | "sparkle"
  | "smile"
  | "tooth"
  | "whitening";

export const treatments: {
  title: string;
  description: string;
  icon: TreatmentIcon;
}[] = [
  {
    title: "Implantología",
    description:
      "Recupera dientes fijos y la seguridad al comer con implantes de titanio y cirugía guiada por computadora.",
    icon: "implant",
  },
  {
    title: "Ortodoncia",
    description:
      "Alineamos tu sonrisa con brackets estéticos o alineadores transparentes, con seguimiento cercano.",
    icon: "braces",
  },
  {
    title: "Estética dental",
    description:
      "Carillas, coronas y diseño digital para una sonrisa natural, armónica y a tu medida.",
    icon: "sparkle",
  },
  {
    title: "Odontopediatría",
    description:
      "Un espacio amable para que los más pequeños aprendan a cuidar sus dientes sin miedo.",
    icon: "smile",
  },
  {
    title: "Odontología general",
    description:
      "Limpiezas, empastes y prevención con diagnóstico digital para mantener tu boca sana.",
    icon: "tooth",
  },
  {
    title: "Blanqueamiento",
    description:
      "Aclara el tono de tus dientes de forma segura, con resultados visibles desde la primera sesión.",
    icon: "whitening",
  },
];

export const stats = [
  { value: "15+", label: "años cuidando sonrisas" },
  { value: "1.200+", label: "pacientes atendidos" },
  { value: "4,9", label: "valoración en Google" },
  { value: "6", label: "especialidades dentales" },
] as const;

export const values = [
  "Diagnóstico digital 3D en la primera visita",
  "Protocolos de esterilización certificados",
  "Financiación hasta 24 meses sin intereses",
  "Atención puntual, sin prisas y sin sorpresas",
] as const;

export const timeSlots = [
  "09:00",
  "10:00",
  "11:00",
  "12:00",
  "15:00",
  "16:00",
  "17:00",
  "18:00",
  "19:00",
] as const;
