import Link from "next/link";
import { apiGet, type Check, type Project } from "../lib";

export default async function HomePage() {
  const { data: projects } = await apiGet<Project[]>("/projects");
  const rows = projects ?? [];
  const featured = rows.slice(0, 3);
  const { data: hotelChecks } = await apiGet<Check[]>("/projects/hotelops/checks");

  return (
    <>
      <section className="hero">
        <p className="eyebrow">Evidence-based DevOps assessment</p>
        <h1>Prove infrastructure skill by doing the work.</h1>
        <p className="lead">
          The platform gives you a workload and a brief. You build the infrastructure, deploy it,
          break it, fix it, and the checks decide what is true. No badges for watching videos.
        </p>
        <div className="hero-actions">
          <Link href="/projects" className="button-link">
            Browse projects
          </Link>
          <Link href="/docs" className="button-link secondary">
            How verification works
          </Link>
        </div>
        <dl className="stats">
          <div>
            <dt>Projects</dt>
            <dd>{rows.length}</dd>
          </div>
          <div>
            <dt>Checks on HotelOps</dt>
            <dd>{hotelChecks?.length ?? 0}</dd>
          </div>
          <div>
            <dt>Paid services required</dt>
            <dd>0</dd>
          </div>
          <div>
            <dt>Verifier engine</dt>
            <dd>In build</dd>
          </div>
        </dl>
      </section>

      <section>
        <h2>How it works</h2>
        <div className="grid grid-4">
          <div className="card step">
            <span className="step-number">1</span>
            <h3>Pick a project</h3>
            <p className="muted">
              Read the brief, prerequisites and the acceptance checks before you start.
            </p>
          </div>
          <div className="card step">
            <span className="step-number">2</span>
            <h3>Build the infrastructure</h3>
            <p className="muted">
              Your VM, your firewall, your database, your backups. The platform supplies the app.
            </p>
          </div>
          <div className="card step">
            <span className="step-number">3</span>
            <h3>Run the checks</h3>
            <p className="muted">
              Deterministic checks with timeouts and an allow-list. Results are versioned and
              stored.
            </p>
          </div>
          <div className="card step">
            <span className="step-number">4</span>
            <h3>Show evidence</h3>
            <p className="muted">
              A portfolio that separates verified facts from your own claims.
            </p>
          </div>
        </div>
      </section>

      <section>
        <div className="section-head">
          <h2>Start with these</h2>
          <Link href="/projects" className="muted">
            All {rows.length} projects
          </Link>
        </div>
        <div className="grid grid-3">
          {featured.map((project) => (
            <Link key={project.slug} href={`/projects/${project.slug}`} className="card card-link">
              <h3>{project.title}</h3>
              <p className="muted">{project.description}</p>
              <p>
                <span className="tag">{project.level}</span>
                <span className="tag">v{project.version}</span>
              </p>
            </Link>
          ))}
        </div>
      </section>

      <section>
        <h2>Rules the platform keeps</h2>
        <div className="grid grid-2">
          <div className="card">
            <h3>Evidence over opinion</h3>
            <p className="muted">
              A check passes or fails at a time and version. An explanation never turns a broken
              deployment into a pass.
            </p>
          </div>
          <div className="card">
            <h3>You own your infrastructure</h3>
            <p className="muted">
              The platform receives scoped access only. It never takes control of your laptop, VM
              or cloud account.
            </p>
          </div>
          <div className="card">
            <h3>Free first</h3>
            <p className="muted">
              Core work runs on open-source tools and local compute. No paid API is required.
            </p>
          </div>
          <div className="card">
            <h3>Safe failure</h3>
            <p className="muted">
              Incidents are opt-in, isolated, bounded, reversible and audited. No target outside
              your lab.
            </p>
          </div>
        </div>
      </section>
    </>
  );
}
