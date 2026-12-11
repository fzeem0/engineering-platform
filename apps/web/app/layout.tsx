import type { Metadata } from "next";
import Link from "next/link";
import { apiGet, type Me } from "../lib";
import "./globals.css";

export const metadata: Metadata = {
  title: "Engineering Platform",
  description: "Prove DevOps skill with verified, evidence-backed projects.",
};

export default async function RootLayout({ children }: { children: React.ReactNode }) {
  const { data: user } = await apiGet<Me>("/auth/me");

  return (
    <html lang="en">
      <body>
        <header>
          <nav>
            <strong>Engineering Platform</strong>
            <Link href="/">Projects</Link>
            {user && <Link href="/dashboard">Dashboard</Link>}
          </nav>
          <nav>
            {user ? (
              <>
                <span className="muted">{user.email}</span>
                <Link href="/dashboard">My attempts</Link>
              </>
            ) : (
              <>
                <Link href="/login">Sign in</Link>
                <Link href="/register">Register</Link>
              </>
            )}
          </nav>
        </header>
        <main>{children}</main>
      </body>
    </html>
  );
}
