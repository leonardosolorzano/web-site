import Image from "next/image";

import { assetUrl } from "@/lib/api";

interface AvatarProps {
  src?: string | null;
  alt: string;
  size?: number;
  className?: string;
}

/** Circular avatar with a fallback when no profile image is set. */
export function Avatar({ src, alt, size = 40, className = "" }: AvatarProps) {
  const url = src ? assetUrl(src) : "";
  const initials = alt.slice(0, 2).toUpperCase();

  if (url) {
    return (
      <Image
        src={url}
        alt={alt}
        width={size}
        height={size}
        className={`rounded-full object-cover bg-zinc-200 dark:bg-zinc-800 ${className}`}
      />
    );
  }

  return (
    <span
      className={`inline-flex items-center justify-center rounded-full bg-zinc-200 text-sm font-semibold text-zinc-700 dark:bg-zinc-800 dark:text-zinc-200 ${className}`}
      style={{ width: size, height: size }}
      aria-hidden
    >
      {initials}
    </span>
  );
}
