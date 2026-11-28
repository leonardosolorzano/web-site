"use client";

import Link from "next/link";
import Image from "next/image";
import { useCallback, useEffect, useState } from "react";

import { api, assetUrl, ApiError } from "@/lib/api";
import { useAuth } from "@/lib/auth-context";
import type { Photo } from "@/lib/types";

export default function FeedPage() {
  const { user } = useAuth();
  const [photos, setPhotos] = useState<Photo[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [deletingId, setDeletingId] = useState<number | null>(null);

  const load = useCallback(async () => {
    try {
      setPhotos(await api.listPhotos());
      setError(null);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not load photos.");
      setPhotos([]);
    }
  }, []);

  useEffect(() => {
    load();
  }, [load]);

  async function handleDelete(id: number) {
    if (!window.confirm("Delete this photo?")) return;
    setDeletingId(id);
    try {
      await api.deletePhoto(id);
      setPhotos((prev) => (prev ? prev.filter((p) => p.id !== id) : prev));
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not delete photo.");
    } finally {
      setDeletingId(null);
    }
  }

  return (
    <section className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-semibold tracking-tight">
          Hi, {user?.username} 👋
        </h1>
        <Link
          href="/upload"
          className="rounded-md bg-zinc-900 px-4 py-2 text-sm font-semibold text-white hover:bg-zinc-700 dark:bg-white dark:text-black dark:hover:bg-zinc-200"
        >
          New photo
        </Link>
      </div>

      {error && (
        <p className="rounded-md bg-red-50 px-3 py-2 text-sm text-red-600 dark:bg-red-950/40 dark:text-red-400">
          {error}
        </p>
      )}

      {photos === null ? (
        <p className="text-sm text-zinc-500 dark:text-zinc-400">Loading photos…</p>
      ) : photos.length === 0 ? (
        <EmptyState />
      ) : (
        <ul className="grid grid-cols-1 gap-5 sm:grid-cols-2">
          {photos.map((photo) => (
            <li
              key={photo.id}
              className="overflow-hidden rounded-xl border border-zinc-200 bg-white dark:border-zinc-800 dark:bg-zinc-950"
            >
              <div className="relative aspect-square w-full bg-zinc-100 dark:bg-zinc-900">
                <Image
                  src={assetUrl(photo.image_url)}
                  alt={photo.caption ?? "Photo"}
                  fill
                  sizes="(max-width: 640px) 100vw, 50vw"
                  className="object-cover"
                  unoptimized
                />
              </div>
              <div className="flex items-start justify-between gap-3 p-3">
                <p className="text-sm text-zinc-700 dark:text-zinc-300">
                  {photo.caption || <span className="text-zinc-400">No caption</span>}
                </p>
                <button
                  type="button"
                  onClick={() => handleDelete(photo.id)}
                  disabled={deletingId === photo.id}
                  className="shrink-0 text-sm font-medium text-red-600 hover:text-red-700 disabled:opacity-50 dark:text-red-400"
                >
                  {deletingId === photo.id ? "Deleting…" : "Delete"}
                </button>
              </div>
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}

function EmptyState() {
  return (
    <div className="rounded-xl border border-dashed border-zinc-300 p-10 text-center dark:border-zinc-700">
      <p className="text-zinc-600 dark:text-zinc-400">You haven&apos;t posted any photos yet.</p>
      <Link
        href="/upload"
        className="mt-3 inline-block text-sm font-semibold text-zinc-900 underline dark:text-white"
      >
        Upload your first photo
      </Link>
    </div>
  );
}
