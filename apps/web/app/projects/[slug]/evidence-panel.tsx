"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";

const KINDS = ["note", "output", "log", "link"];

export default function EvidencePanel({ slug }: { slug: string }) {
  const router = useRouter();
  const [title, setTitle] = useState("");
  const [kind, setKind] = useState("note");
  const [content, setContent] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [message, setMessage] = useState<string | null>(null);

  async function save() {
    setBusy(true);
    setError(null);
    setMessage(null);
    const response = await fetch(`/api/projects/${slug}/evidence`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ title, kind, content }),
    });
    setBusy(false);

    if (response.status === 401) {
      setError("Sign in first to store evidence.");
      return;
    }
    if (!response.ok) {
      setError("Could not store the evidence. Check the fields and try again.");
      return;
    }
    const body = (await response.json()) as { sha256: string };
    setMessage(`Stored. sha256 ${body.sha256.slice(0, 16)}...`);
    setTitle("");
    setContent("");
    router.refresh();
  }

  return (
    <div className="verify-panel">
      <p className="muted small">
        Passwords, tokens, keys and private keys are removed before the text is stored. The SHA-256
        hash proves the text did not change.
      </p>
      <div className="field">
        <label htmlFor="evidence-title">Title</label>
        <input
          id="evidence-title"
          value={title}
          onChange={(event) => setTitle(event.target.value)}
          placeholder="Backup restore output"
          maxLength={200}
        />
      </div>
      <div className="field">
        <label htmlFor="evidence-kind">Kind</label>
        <select id="evidence-kind" value={kind} onChange={(event) => setKind(event.target.value)}>
          {KINDS.map((option) => (
            <option key={option} value={option}>
              {option}
            </option>
          ))}
        </select>
      </div>
      <div className="field">
        <label htmlFor="evidence-content">Text</label>
        <textarea
          id="evidence-content"
          value={content}
          onChange={(event) => setContent(event.target.value)}
          rows={5}
          placeholder="Paste command output, a log extract or your notes."
        />
      </div>
      <button onClick={save} disabled={busy || !title.trim() || !content.trim()}>
        {busy ? "Saving..." : "Store evidence"}
      </button>
      {message && <p className="ok">{message}</p>}
      {error && (
        <p className="error">
          {error} <a href="/login">Sign in</a>
        </p>
      )}
    </div>
  );
}
