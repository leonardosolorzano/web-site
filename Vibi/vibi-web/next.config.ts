import type { NextConfig } from "next";

const apiOrigin = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

// Allow next/image to optimize images served by the backend's /uploads static dir.
const remotePatterns = (() => {
  try {
    const url = new URL(apiOrigin);
    return [
      {
        protocol: url.protocol.replace(":", "") as "http" | "https",
        hostname: url.hostname,
        port: url.port || "",
        pathname: "/uploads/**",
      },
    ];
  } catch {
    return [{ protocol: "http" as "http" | "https", hostname: "localhost", port: "8000", pathname: "/uploads/**" }];
  }
})();

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
  images: {
    remotePatterns,
  },
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
