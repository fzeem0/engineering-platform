import Link from "next/link";
import { apiGet, type Attempt, type Me } from "../../lib";
import LogoutButton from "../dashboard/logout";

export default async function PortfolioPage() {
  const { status, data: user } = await apiGet<Me>("/auth/me");

  if (status === 401 || !user) {
    return (
      <>
        <p className="eyebrow">Portfolio</p>
        <h1>Your evidence-backed portfolio</h1>
        <p className="lead">
          The portfolio shows verified check results next to your own claims, and keeps the two
          apart on purpose.
        </p>
        <div className="card">
          <h2>Sign in to see yours</h2>
          <p className="muted">
            Portfolio pages are private by default. You choose what becomes public.
          </p>
          <p>
            <Link href="/login" className="button-link">
              Sign in
            </Link>{" "}
            <Link href="/register" className="button-link secondary">
              Create account
            </Link>
          </p>
        </div>
        <div className="grid grid-2">
          <div className="card">
            <h3>Verified facts</h3>
            <p className="muted">
              Check results with timestamps, verifier version and evidence references. A machine
              made these, not you.
            </p>
          </div>
          <div className="card">
            <h3>Your claims</h3>
            <p className="muted">
              Your role, decisions and lessons, clearly labelled as self-reported until reviewed.
            </p>
          </div>
        </div>
      </>
    );
  }

  const { data: attempts } = await apiGet<Attempt[]>("/attempts");
  const rows = attempts ?? [];
  const active = rows.filter((row) => row.state === "in_progress");

  return (
    <>
      <p className="eyebrow">Portfolio</p>
      <h1>{user.email}</h1>
      <p className="muted">
        Role: {user.role}. <LogoutButton />
      </p>

      <dl className="stats stats-flat">
        <div>
          <dt>Attempts</dt>
          <dd>{rows.length}</dd>
        </div>
        <div>
          <dt>In progress</dt>
          <dd>{active.length}</dd>
        </div>
        <div>
          <dt>Verified checks</dt>
          <dd>0</dd>
        </div>
        <div>
          <dt>Public projects</dt>
          <dd>0</dd>
        </div>
      </dl>

      <section className="card">
        <div className="card-top">
          <h2>Verified results</h2>
          <span className="badge badge-idle">verifier not built</span>
        </div>
        <p className="muted">
          When the verifier runs, each check result appears here with its timestamp and version.
          Right now there are no results, and the page says so instead of showing a fake score.
        </p>
      </section>

      <section className="card">
        <div className="card-top">
          <h2>Projects you started</h2>
          <span className="tag">{rows.length}</span>
        </div>
        {rows.length === 0 ? (
          <p className="muted">
            Nothing yet. Open a project in the <Link href="/projects">catalog</Link> and start an
            attempt.
          </p>
        ) : (
          <table>
            <thead>
              <tr>
                <th>Project</th>
                <th>Version</th>
                <th>State</th>
                <th>Started</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((attempt) => (
                <tr key={attempt.id}>
                  <td>
                    <Link href={`/projects/${attempt.project}`}>{attempt.project_title}</Link>
                  </td>
                  <td>{attempt.version}</td>
                  <td>
                    <span className="badge">{attempt.state}</span>
                  </td>
                  <td>{new Date(attempt.started_at).toLocaleDateString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>

      <section className="card">
        <div className="card-top">
          <h2>Incident write-ups</h2>
          <span className="badge badge-idle">not built</span>
        </div>
        <p className="muted">
          Each incident will record the injected condition, the symptoms, your diagnosis, the fix,
          recovery proof and what changed afterwards.
        </p>
      </section>

      <section className="card">
        <div className="card-top">
          <h2>Export</h2>
          <span className="badge badge-idle">not built</span>
        </div>
        <p className="muted">
          Markdown and PDF export with redaction of secrets, private addresses and credentials.
        </p>
      </section>
    </>
  );
}
