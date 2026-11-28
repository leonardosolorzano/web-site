"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";

import { useAuth } from "@/lib/auth-context";
import { Avatar } from "./Avatar";

export function Navbar() {
  const { user, logout } = useAuth();
  const router = useRouter();

  async function handleLogout() {
    await logout();
    router.replace("/login");
  }

  return (
    <header className="sticky top-0 z-10 border-b border-zinc-200 bg-white/80 backdrop-blur dark:border-zinc-800 dark:bg-black/80">
      <nav className="mx-auto flex h-14 w-full max-w-3xl items-center justify-between px-4">
        <Link href="/" className="text-lg font-bold tracking-tight">
          Vibi
        </Link>

        {user && (
          <div className="flex items-center gap-4">
            <Link
              href="/upload"
              className="text-sm font-medium text-zinc-700 hover:text-black dark:text-zinc-300 dark:hover:text-white"
            >
              Upload
            </Link>
            <Link href="/profile" className="block">
              <Avatar src={user.profile_image_url} alt={user.username} size={32} />
            </Link>
            <button
              type="button"
              onClick={handleLogout}
              className="text-sm font-medium text-zinc-500 hover:text-zinc-900 dark:text-zinc-400 dark:hover:text-zinc-100"
            >
              Log out
            </button>
          </div>
        )}
      </nav>
    </header>
  );
}
