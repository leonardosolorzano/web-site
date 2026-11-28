import type { ReactNode, SVGProps } from "react";

export type IconName =
  | "tooth"
  | "braces"
  | "sparkle"
  | "shield"
  | "heart"
  | "smile"
  | "phone"
  | "mail"
  | "pin"
  | "clock"
  | "check"
  | "arrow"
  | "calendar"
  | "menu"
  | "close"
  | "chevron"
  | "implant"
  | "whitening";

const paths: Record<IconName, ReactNode> = {
  tooth: (
    <path d="M12 5.6C10.3 4.3 7 3.8 5.6 6.3c-1.1 2 0 4.7.6 6.9.4 1.6.5 3.2.9 4.8.2 1 .6 1.8 1.4 1.8.9 0 1.1-1.3 1.3-2.5.2-1.4.5-2.7 2.2-2.7s2 1.3 2.2 2.7c.2 1.2.4 2.5 1.3 2.5.8 0 1.2-.8 1.4-1.8.4-1.6.5-3.2.9-4.8.6-2.2 1.7-4.9.6-6.9C17 3.8 13.7 4.3 12 5.6Z" />
  ),
  braces: (
    <>
      <rect x="3.5" y="7" width="17" height="10" rx="3" />
      <path d="M8 7v10M12 7v10M16 7v10" />
      <path d="M3.5 12h17" />
    </>
  ),
  sparkle: (
    <>
      <path d="m12 3 1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3Z" />
      <path d="M19 16.5 19.7 18.3 21.5 19 19.7 19.7 19 21.5 18.3 19.7 16.5 19 18.3 18.3 19 16.5Z" />
    </>
  ),
  shield: (
    <>
      <path d="m12 3 7 3v5.6c0 4.5-3 7.6-7 9.4-4-1.8-7-4.9-7-9.4V6l7-3Z" />
      <path d="m9 12 2 2 4-4" />
    </>
  ),
  heart: (
    <path d="M12 20s-7-4.4-7-9.5A4.5 4.5 0 0 1 12 7a4.5 4.5 0 0 1 7 3.5C19 15.6 12 20 12 20Z" />
  ),
  smile: (
    <>
      <circle cx="12" cy="12" r="9" />
      <path d="M8.5 14.5a4.5 4.5 0 0 0 7 0" />
      <path d="M9 9.5h.01M15 9.5h.01" />
    </>
  ),
  phone: (
    <path d="M7.3 3.8 9.5 8a1.8 1.8 0 0 1-.4 2.2l-1.1 1a13.7 13.7 0 0 0 4.8 4.8l1-1.1a1.8 1.8 0 0 1 2.2-.4l4.2 2.2a1.6 1.6 0 0 1 .8 1.7 3.4 3.4 0 0 1-3.4 2.9C11 21.2 2.8 13 2.8 6.4a3.4 3.4 0 0 1 2.9-3.4 1.6 1.6 0 0 1 1.6.8Z" />
  ),
  mail: (
    <>
      <rect x="3" y="5" width="18" height="14" rx="2.5" />
      <path d="m3.8 7 7.3 5.4a1.5 1.5 0 0 0 1.8 0L20.2 7" />
    </>
  ),
  pin: (
    <>
      <path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0Z" />
      <circle cx="12" cy="10" r="2.8" />
    </>
  ),
  clock: (
    <>
      <circle cx="12" cy="12" r="9" />
      <path d="M12 7.5V12l3 2" />
    </>
  ),
  check: <path d="m5 12.5 4.2 4.2L19 6.8" />,
  arrow: <path d="M4.5 12h15M13 5.5l6.5 6.5-6.5 6.5" />,
  calendar: (
    <>
      <rect x="3.5" y="5" width="17" height="16" rx="2.5" />
      <path d="M8 3v4M16 3v4M3.5 10h17" />
    </>
  ),
  menu: <path d="M4 7h16M4 12h16M4 17h16" />,
  close: <path d="m6 6 12 12M18 6 6 18" />,
  chevron: <path d="m6 9 6 6 6-6" />,
  implant: (
    <>
      <path d="M12 3v3.5M9.5 6.5h5" />
      <path d="M9.5 9.5h5M9.5 12.5h5M10 15.5h4" />
      <path d="M10.5 18.5h3M12 15.5v5" />
      <path d="M7 9.5h10" />
    </>
  ),
  whitening: (
    <>
      <path d="M10 6.2C8.6 5.1 5.9 4.7 4.8 6.7c-.9 1.7 0 3.9.5 5.7.3 1.3.4 2.6.7 3.9.2.8.5 1.4 1.1 1.4.7 0 .9-1 1-2 .2-1.1.4-2.2 1.9-2.2s1.7 1.1 1.9 2.2c.2 1 .3 2 1 2 .7 0 1-.6 1.2-1.4.3-1.3.4-2.6.7-3.9.4-1.5 1.1-3.3.9-4.8" />
      <path d="M17 3.5 17.7 5.3 19.5 6 17.7 6.7 17 8.5 16.3 6.7 14.5 6 16.3 5.3 17 3.5Z" />
    </>
  ),
};

export function Icon({
  name,
  className,
  ...props
}: SVGProps<SVGSVGElement> & { name: IconName }) {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth={1.7}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      focusable="false"
      className={className}
      {...props}
    >
      {paths[name]}
    </svg>
  );
}

export function WhatsAppIcon({ className, ...props }: SVGProps<SVGSVGElement>) {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="currentColor"
      aria-hidden="true"
      focusable="false"
      className={className}
      {...props}
    >
      <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z" />
    </svg>
  );
}

export function GoogleIcon({ className, ...props }: SVGProps<SVGSVGElement>) {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="currentColor"
      aria-hidden="true"
      focusable="false"
      className={className}
      {...props}
    >
      <path d="M21.35 11.1h-9.17v2.73h6.51c-.33 3.81-3.5 5.44-6.5 5.44C8.36 19.27 5 16.25 5 12c0-4.1 3.2-7.27 7.2-7.27 3.09 0 4.9 1.97 4.9 1.97L19 4.72S16.56 2 12.1 2C6.42 2 2.03 6.8 2.03 12c0 5.05 4.13 10 10.22 10 5.35 0 9.25-3.67 9.25-9.09 0-1.15-.15-1.81-.15-1.81Z" />
    </svg>
  );
}

export function StarIcon({ className, ...props }: SVGProps<SVGSVGElement>) {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="currentColor"
      aria-hidden="true"
      focusable="false"
      className={className}
      {...props}
    >
      <path d="m12 2.6 2.85 5.78 6.38.93-4.62 4.5 1.09 6.35L12 17.16l-5.7 3.01 1.09-6.35-4.62-4.5 6.38-.93L12 2.6Z" />
    </svg>
  );
}

export function InstagramIcon({ className, ...props }: SVGProps<SVGSVGElement>) {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth={1.7}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      focusable="false"
      className={className}
      {...props}
    >
      <rect x="2.5" y="2.5" width="19" height="19" rx="5.5" />
      <circle cx="12" cy="12" r="4.2" />
      <path d="M17.6 6.4h.01" />
    </svg>
  );
}

export function FacebookIcon({ className, ...props }: SVGProps<SVGSVGElement>) {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="currentColor"
      aria-hidden="true"
      focusable="false"
      className={className}
      {...props}
    >
      <path d="M14 9h3V6h-3c-2.2 0-4 1.8-4 4v2H7v3h3v7h3v-7h3l1-3h-4v-2c0-.6.4-1 1-1Z" />
    </svg>
  );
}
