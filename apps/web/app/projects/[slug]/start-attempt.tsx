"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";

export default function StartAttempt({ slug }: { slug: string }) {
  const router = useRouter();
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function start() {
    setBusy(true);
    setError(null);
    setMessage(null);
    const response = await fetch(`/api/projects/${slug}/attempts`, { method: "POST" });
    setBusy(false);

    if (response.status === 401) {
      setError("Sign in first to start this project.");
      return;
    }
    if (!response.ok) {
      setError("Could not start the attempt. Try again.");
      return;
    }
    const body = (await response.json()) as { created: boolean };
    setMessage(body.created ? "Attempt started." : "You already started this attempt.");
    router.refresh();
  }

  return (
    <div style={{ marginTop: 16 }}>
      <button onClick={start} disabled={busy}>
        {busy ? "Starting..." : "Start attempt"}
      </button>{" "}
      <a className="muted" href="/dashboard">
        Go to dashboard
      </a>
      {message && <p className="ok">{message}</p>}
      {error && (
        <p className="error">
          {error} <a href="/login">Sign in</a>
        </p>
      )}
    </div>
  );
}
