import type { Metadata } from "next";
import Link from "next/link";
import { apiGet, type Me } from "../lib";
import "./globals.css";

export const metadata: Metadata = {
  title: "Engineering Platform",
  description:
    "Prove DevOps skill with real deployments, deterministic checks and evidence-backed portfolios.",
};

export default async function RootLayout({ children }: { children: React.ReactNode }) {
  const { data: user } = await apiGet<Me>("/auth/me");

  return (
    <html lang="en">
      <body>
        <header className="site-header">
          <Link href="/" className="brand">
            Engineering Platform
          </Link>
          <nav className="site-nav">
            <Link href="/projects">Projects</Link>
            <Link href="/docs">How it works</Link>
            <Link href="/portfolio">Portfolio</Link>
            {user && <Link href="/dashboard">Dashboard</Link>}
          </nav>
          <nav className="site-nav site-nav-account">
            {user ? (
              <span className="muted">{user.email}</span>
            ) : (
              <>
                <Link href="/login">Sign in</Link>
                <Link href="/register" className="nav-cta">
                  Create account
                </Link>
              </>
            )}
          </nav>
        </header>

        <main>{children}</main>

        <footer className="site-footer">
          <div>
            <strong>Engineering Platform</strong>
            <p className="muted">
              Development preview. Verification engine, evidence store and incident lab are being
              built. Nothing here is a course certificate.
            </p>
          </div>
          <div className="footer-links">
            <Link href="/projects">Projects</Link>
            <Link href="/docs">How it works</Link>
            <Link href="/portfolio">Portfolio</Link>
            <Link href="/register">Start</Link>
          </div>
        </footer>
      </body>
    </html>
  );
}
