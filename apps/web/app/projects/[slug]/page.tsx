import Link from "next/link";
import { notFound } from "next/navigation";
import { apiGet, type Check, type ProjectDetail } from "../../../lib";
import StartAttempt from "./start-attempt";

const MILESTONES = [
  { title: "Environment ready", body: "Host prepared, access hardened, tool versions pinned." },
  { title: "Core deployment", body: "Database, workload and proxy running with health checks." },
  { title: "Security and data", body: "Least privilege, TLS, backups and a tested restore." },
  { title: "Observability", body: "Metrics, logs, dashboards and an alert that fires." },
  { title: "Evidence pack", body: "Check output, incident notes and cleanup proof recorded." },
];

export default async function ProjectPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const { status, data: project } = await apiGet<ProjectDetail>(`/projects/${slug}`);
  if (status === 404) notFound();
  if (!project) {
    return <div className="card">Project could not be loaded. The API may be starting.</div>;
  }
  const { data: checks } = await apiGet<Check[]>(`/projects/${slug}/checks`);
  const rows = checks ?? [];

  return (
    <>
      <p className="crumb">
        <Link href="/projects">Projects</Link> / {project.slug}
      </p>

      <header className="page-head">
        <div>
          <h1>{project.title}</h1>
          <p className="muted">{project.description}</p>
          <p>
            <span className="tag">{project.level}</span>
            <span className="tag">version {project.version}</span>
            <span className="tag">verifier {project.verifier_version}</span>
          </p>
        </div>
      </header>

      <div className="layout-two">
        <div>
          <section className="card">
            <h2>Brief</h2>
            <p>{project.spec}</p>
            <h3>Prerequisites</h3>
            <p className="muted">{project.prerequisites}</p>
            <p className="muted">
              Full specification and tool versions: <code>projects/{project.slug}/README.md</code>{" "}
              in the repository.
            </p>
          </section>

          <section className="card">
            <div className="card-top">
              <h2>Milestones</h2>
              <span className="tag">roadmap</span>
            </div>
            <ol className="milestones">
              {MILESTONES.map((milestone, index) => (
                <li key={milestone.title}>
                  <span className="step-number">{index + 1}</span>
                  <div>
                    <strong>{milestone.title}</strong>
                    <p className="muted">{milestone.body}</p>
                  </div>
                </li>
              ))}
            </ol>
            <p className="muted small">
              Milestone state is not stored yet. This list describes the intended order.
            </p>
          </section>

          <section className="card">
            <div className="card-top">
              <h2>Acceptance checks</h2>
              <span className="tag">{rows.length} checks</span>
            </div>
            {rows.length === 0 ? (
              <p className="muted">No checks registered for this project yet.</p>
            ) : (
              <table>
                <thead>
                  <tr>
                    <th>Check id</th>
                    <th>What it proves</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  {rows.map((check) => (
                    <tr key={check.id}>
                      <td>
                        <code>{check.id}</code>
                      </td>
                      <td>{check.description}</td>
                      <td>
                        <span className="badge badge-idle">
                          {check.implemented ? "Runnable" : "Not run"}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
            <p className="muted small">
              Checks are code, not prompts. The verifier engine is not built yet, so every status
              is honest: nothing has been run.
            </p>
          </section>

          <section className="card">
            <div className="card-top">
              <h2>Incident lab</h2>
              <span className="tag">opt-in</span>
            </div>
            <p className="muted">
              A bounded incident for this project will be available in a disposable lab: one
              approved action, a watchdog, a stop switch and automatic cleanup. Not available yet.
            </p>
          </section>

          <section className="card">
            <div className="card-top">
              <h2>Evidence</h2>
              <span className="tag">not stored yet</span>
            </div>
            <p className="muted">
              Deployment URLs, check output, logs, screenshots and your own notes will be stored
              here with visibility controls and secret redaction.
            </p>
          </section>
        </div>

        <aside>
          <div className="card side-card">
            <h2>Your attempt</h2>
            <p className="muted">
              Starting an attempt pins version {project.version}. You keep building on your own
              infrastructure.
            </p>
            <StartAttempt slug={project.slug} />
            <hr />
            <ul className="facts">
              <li>
                <span>Target</span>
                <strong>your own lab</strong>
              </li>
              <li>
                <span>Supplied app</span>
                <strong>starter folder</strong>
              </li>
              <li>
                <span>Estimated effort</span>
                <strong>{project.level === "foundation" ? "1 to 2 weeks" : "2 to 4 weeks"}</strong>
              </li>
              <li>
                <span>Paid services</span>
                <strong>none required</strong>
              </li>
            </ul>
          </div>

          <div className="card side-card">
            <h3>Also in the catalog</h3>
            <ul className="plain-list">
              <li>
                <Link href="/projects">All projects</Link>
              </li>
              <li>
                <Link href="/docs">How checks work</Link>
              </li>
              <li>
                <Link href="/portfolio">Your portfolio</Link>
              </li>
            </ul>
          </div>
        </aside>
      </div>
    </>
  );
}
