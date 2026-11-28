"use client";

import { useEffect, useRef, useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";

import { api, ApiError } from "@/lib/api";
import { useAuth } from "@/lib/auth-context";
import { profileSchema, validateImageFile, type ProfileValues } from "@/lib/validations";
import { Avatar } from "@/components/Avatar";

export default function ProfilePage() {
  const { user, refreshUser } = useAuth();
  const fileRef = useRef<HTMLInputElement>(null);
  const [profileError, setProfileError] = useState<string | null>(null);
  const [profileSubmitting, setProfileSubmitting] = useState(false);

  const {
    register,
    handleSubmit,
    setError,
    reset,
    formState: { errors, isSubmitting, isDirty },
  } = useForm<ProfileValues>({
    resolver: zodResolver(profileSchema),
    defaultValues: { username: user?.username ?? "", email: user?.email ?? "" },
  });

  // Keep the form in sync if the user is refreshed (e.g. after image upload).
  useEffect(() => {
    if (user) reset({ username: user.username, email: user.email });
  }, [user, reset]);

  async function handleProfileImage(e: React.ChangeEvent<HTMLInputElement>) {
    const f = e.target.files?.[0];
    if (!f) return;
    const err = validateImageFile(f);
    if (err) {
      setProfileError(err);
      return;
    }
    setProfileError(null);
    setProfileSubmitting(true);
    try {
      await api.uploadProfileImage(f);
      await refreshUser();
    } catch (apiErr) {
      setProfileError(apiErr instanceof ApiError ? apiErr.message : "Could not update image.");
    } finally {
      setProfileSubmitting(false);
      if (fileRef.current) fileRef.current.value = "";
    }
  }

  async function onSubmit(values: ProfileValues) {
    try {
      await api.updateMe({ username: values.username, email: values.email });
      await refreshUser();
    } catch (err) {
      const message = err instanceof ApiError ? err.message : "Could not update profile.";
      const lower = message.toLowerCase();
      if (lower.includes("username")) setError("username", { message });
      else if (lower.includes("email")) setError("email", { message });
      else setError("root", { message });
    }
  }

  if (!user) return null;

  return (
    <section className="mx-auto w-full max-w-md space-y-8">
      <h1 className="text-2xl font-semibold tracking-tight">Your profile</h1>

      {/* Profile image */}
      <div className="flex items-center gap-5">
        <Avatar src={user.profile_image_url} alt={user.username} size={80} />
        <div className="space-y-2">
          <button
            type="button"
            onClick={() => fileRef.current?.click()}
            disabled={profileSubmitting}
            className="rounded-md border border-zinc-300 px-3 py-1.5 text-sm font-medium hover:bg-zinc-100 disabled:opacity-60 dark:border-zinc-700 dark:hover:bg-zinc-900"
          >
            {profileSubmitting ? "Uploading…" : "Change photo"}
          </button>
          <input
            ref={fileRef}
            type="file"
            accept="image/jpeg,image/png,image/webp"
            className="hidden"
            onChange={handleProfileImage}
          />
          {profileError && (
            <p className="text-sm text-red-600 dark:text-red-400">{profileError}</p>
          )}
        </div>
      </div>

      {/* Edit profile */}
      <form onSubmit={handleSubmit(onSubmit)} className="space-y-4" noValidate>
        {errors.root && (
          <p className="rounded-md bg-red-50 px-3 py-2 text-sm text-red-600 dark:bg-red-950/40 dark:text-red-400">
            {errors.root.message}
          </p>
        )}
        <label className="block">
          <span className="mb-1 block text-sm font-medium">Username</span>
          <input type="text" className="input" {...register("username")} />
          {errors.username && (
            <span className="mt-1 block text-sm text-red-600 dark:text-red-400">
              {errors.username.message}
            </span>
          )}
        </label>

        <label className="block">
          <span className="mb-1 block text-sm font-medium">Email</span>
          <input type="email" className="input" {...register("email")} />
          {errors.email && (
            <span className="mt-1 block text-sm text-red-600 dark:text-red-400">
              {errors.email.message}
            </span>
          )}
        </label>

        <button
          type="submit"
          disabled={isSubmitting || !isDirty}
          className="rounded-md bg-zinc-900 px-4 py-2 text-sm font-semibold text-white hover:bg-zinc-700 disabled:opacity-60 dark:bg-white dark:text-black dark:hover:bg-zinc-200"
        >
          {isSubmitting ? "Saving…" : "Save changes"}
        </button>
      </form>

      <div className="border-t border-zinc-200 pt-4 text-sm text-zinc-500 dark:border-zinc-800 dark:text-zinc-400">
        Member since {new Date(user.created_at).toLocaleDateString()}.
      </div>
    </section>
  );
}
