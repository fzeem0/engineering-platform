"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";

export default function RegisterPage() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function submit(event: React.FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError(null);
    const response = await fetch("/api/auth/register", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ email, password }),
    });
    setBusy(false);

    if (response.status === 409) {
      setError("That email is already registered.");
      return;
    }
    if (response.status === 422) {
      setError("Use a valid email and a password of at least 10 characters.");
      return;
    }
    if (!response.ok) {
      setError("Registration failed. Try again.");
      return;
    }
    router.push("/dashboard");
    router.refresh();
  }

  return (
    <>
      <h1>Create an account</h1>
      <p className="muted">
        Already registered? <Link href="/login">Sign in</Link>
      </p>
      <form onSubmit={submit}>
        <div>
          <label htmlFor="email">Email</label>
          <input
            id="email"
            type="email"
            autoComplete="email"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
            required
          />
        </div>
        <div>
          <label htmlFor="password">Password (10 characters minimum)</label>
          <input
            id="password"
            type="password"
            autoComplete="new-password"
            minLength={10}
            value={password}
            onChange={(event) => setPassword(event.target.value)}
            required
          />
        </div>
        <button type="submit" disabled={busy}>
          {busy ? "Creating..." : "Create account"}
        </button>
        {error && <p className="error">{error}</p>}
      </form>
    </>
  );
}
