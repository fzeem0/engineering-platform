"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";

type Result = { check_id: string; status: string; detail: string; duration_ms: number };

export default function VerifyPanel({ slug }: { slug: string }) {
  const router = useRouter();
  const [target, setTarget] = useState("http://host.docker.internal:8081");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [summary, setSummary] = useState<string | null>(null);
  const [results, setResults] = useState<Result[]>([]);

  async function run() {
    setBusy(true);
    setError(null);
    setSummary(null);
    setResults([]);
    const response = await fetch(`/api/projects/${slug}/verify`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ target_url: target }),
    });
    setBusy(false);

    if (response.status === 401) {
      setError("Sign in first to run checks.");
      return;
    }
    if (!response.ok) {
      const body = (await response.json().catch(() => null)) as { detail?: string } | null;
      setError(body?.detail ? String(body.detail) : "Could not run the checks. Try again.");
      return;
    }
    const body = (await response.json()) as {
      passed: number;
      failed: number;
      skipped: number;
      results: Result[];
    };
    setResults(body.results);
    setSummary(`${body.passed} passed, ${body.failed} failed, ${body.skipped} skipped`);
    router.refresh();
  }

  return (
    <div className="verify-panel">
      <p className="muted small">
        The API sends a GET request from inside its container to this URL. Use{" "}
        <code>host.docker.internal</code> for a service on the host machine.
      </p>
      <div className="field">
        <label htmlFor="target">Target URL</label>
        <input
          id="target"
          type="url"
          value={target}
          onChange={(event) => setTarget(event.target.value)}
          placeholder="http://host.docker.internal:8081"
        />
      </div>
      <button onClick={run} disabled={busy || target.trim().length < 8}>
        {busy ? "Running checks..." : "Run checks"}
      </button>
      {summary && <p className="ok">{summary}</p>}
      {error && (
        <p className="error">
          {error} <a href="/login">Sign in</a>
        </p>
      )}
      {results.length > 0 && (
        <ul className="run-list">
          {results.map((result) => (
            <li key={result.check_id}>
              <span className={`badge badge-${result.status}`}>{result.status}</span>
              <code>{result.check_id}</code>
              <span className="muted small">{result.detail}</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
