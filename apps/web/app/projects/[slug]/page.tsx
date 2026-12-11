import Link from "next/link";
import { notFound } from "next/navigation";
import {
  apiGet,
  type Check,
  type EvidenceItem,
  type ProjectDetail,
  type VerifyResult,
} from "../../../lib";
import EvidencePanel from "./evidence-panel";
import StartAttempt from "./start-attempt";
import VerifyPanel from "./verify-panel";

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
  const { data: lastRun } = await apiGet<VerifyResult | null>(`/projects/${slug}/results`);
  const { data: evidence } = await apiGet<EvidenceItem[]>(`/projects/${slug}/evidence`);
  const stored = evidence ?? [];
  const statusById = new Map((lastRun?.results ?? []).map((run) => [run.check_id, run]));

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
              <span className="tag">{rows.filter((row) => row.implemented).length} runnable</span>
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
                        {statusById.has(check.id) ? (
                          <span className={`badge badge-${statusById.get(check.id)?.status}`}>
                            {statusById.get(check.id)?.status}
                          </span>
                        ) : (
                          <span className="badge badge-idle">
                            {check.implemented ? "Runnable" : "No definition"}
                          </span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
            <h3>Run the checks</h3>
            <VerifyPanel slug={project.slug} />
            {lastRun ? (
              <p className="muted small">
                Last run {new Date(lastRun.ran_at).toLocaleString()} against{" "}
                <code>{lastRun.target_url}</code>. Statuses above come from that run.
              </p>
            ) : (
              <p className="muted small">
                No run stored yet. Statuses above are the check definitions, not results.
              </p>
            )}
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
              <span className="tag">{stored.length} stored</span>
            </div>
            {stored.length === 0 ? (
              <p className="muted">
                No evidence yet. Store check output, logs and your own notes to prove what you did.
              </p>
            ) : (
              <table>
                <thead>
                  <tr>
                    <th>Title</th>
                    <th>Kind</th>
                    <th>sha256</th>
                    <th>Stored</th>
                  </tr>
                </thead>
                <tbody>
                  {stored.map((item) => (
                    <tr key={item.id}>
                      <td>{item.title}</td>
                      <td>{item.kind}</td>
                      <td>
                        <code>{item.sha256.slice(0, 12)}...</code>
                      </td>
                      <td>{new Date(item.created_at).toLocaleString()}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
            <h3>Add evidence</h3>
            <EvidencePanel slug={project.slug} />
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
