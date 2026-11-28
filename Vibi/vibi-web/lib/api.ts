// Typed HTTP client for the Vibi backend.
// Auth uses httpOnly cookies set by the backend, so every request sends
// `credentials: "include"`. On a 401 we transparently try `/auth/refresh`
// once and replay the original request (single-flight to avoid loops).

import type { Photo, User, UserCreate, UserLogin, UserUpdate } from "./types";

export const API_URL =
  process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

const API_V1 = "/api/v1";

/** Build a full URL for an asset path returned by the API (e.g. "/uploads/x.png"). */
export function assetUrl(path: string | null | undefined): string {
  if (!path) return "";
  if (path.startsWith("http://") || path.startsWith("https://")) return path;
  return `${API_URL}${path}`;
}

export class ApiError extends Error {
  status: number;
  constructor(status: number, message: string) {
    super(message);
    this.status = status;
    this.name = "ApiError";
  }
}

let refreshPromise: Promise<boolean> | null = null;

async function tryRefresh(): Promise<boolean> {
  if (refreshPromise) return refreshPromise;
  refreshPromise = (async () => {
    try {
      const res = await fetch(`${API_URL}${API_V1}/auth/refresh`, {
        method: "POST",
        credentials: "include",
      });
      return res.ok;
    } catch {
      return false;
    } finally {
      refreshPromise = null;
    }
  })();
  return refreshPromise;
}

type Json = Record<string, unknown> | undefined;

async function request<T>(
  path: string,
  options: {
    method?: string;
    body?: Json | FormData;
  } = {},
  retry = false,
): Promise<T> {
  const isFormData = options.body instanceof FormData;
  const headers: Record<string, string> = { Accept: "application/json" };
  if (!isFormData) headers["Content-Type"] = "application/json";

  let body: BodyInit | null | undefined;
  if (isFormData) {
    body = options.body as FormData;
  } else if (options.body !== undefined) {
    body = JSON.stringify(options.body);
  } else {
    body = undefined;
  }

  const init: RequestInit = {
    method: options.method ?? "GET",
    credentials: "include",
    headers,
    body,
  };

  let res = await fetch(`${API_URL}${API_V1}${path}`, init);

  if (res.status === 401 && !retry) {
    const refreshed = await tryRefresh();
    if (refreshed) {
      return request<T>(path, options, true);
    }
  }

  let data: unknown = null;
  const contentType = res.headers.get("content-type") ?? "";
  if (contentType.includes("application/json")) {
    data = await res.json();
  }

  if (!res.ok) {
    const detail =
      (typeof data === "object" && data && "detail" in data && String((data as { detail: unknown }).detail)) ||
      res.statusText ||
      "Request failed";
    throw new ApiError(res.status, detail);
  }

  return data as T;
}

export const api = {
  // Auth
  register: (data: UserCreate) => request<User>("/auth/register", { method: "POST", body: data as unknown as Json }),
  login: (data: UserLogin) => request<User>("/auth/login", { method: "POST", body: data as unknown as Json }),
  logout: () => request<{ message: string }>("/auth/logout", { method: "POST" }),

  // User
  getMe: () => request<User>("/users/me"),
  updateMe: (data: UserUpdate) => request<User>("/users/me", { method: "PATCH", body: data as unknown as Json }),
  uploadProfileImage: (file: File) => {
    const form = new FormData();
    form.append("file", file);
    return request<User>("/users/me/profile-image", { method: "POST", body: form });
  },

  // Photos
  listPhotos: () => request<Photo[]>("/photos"),
  createPhoto: (file: File, caption: string | null) => {
    const form = new FormData();
    form.append("file", file);
    if (caption) form.append("caption", caption);
    return request<Photo>("/photos", { method: "POST", body: form });
  },
  deletePhoto: (id: number) => request<{ message: string }>(`/photos/${id}`, { method: "DELETE" }),
};
