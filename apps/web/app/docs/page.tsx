import Link from "next/link";

export default function DocsPage() {
  return (
    <>
      <p className="eyebrow">Documentation</p>
      <h1>How this platform works</h1>
      <p className="lead">
        Short version: you build real infrastructure, the platform runs deterministic checks, and
        the portfolio shows only what can be shown.
      </p>

      <div className="layout-two">
        <div>
          <section className="card">
            <h2>The learner journey</h2>
            <ol className="numbered">
              <li>Create an account and read the safety rules.</li>
              <li>Open a project and read the brief, prerequisites and checks.</li>
              <li>Start an attempt. The project version is pinned.</li>
              <li>Build the infrastructure yourself on your own lab target.</li>
              <li>Run the checks against your deployment.</li>
              <li>Record evidence and explain the trade-offs you made.</li>
              <li>Run an incident if the project has one, then prove recovery.</li>
              <li>Publish the parts you want in your portfolio.</li>
            </ol>
          </section>

          <section className="card">
            <h2>Verification model</h2>
            <p className="muted">
              Every check is code. Each result carries a status, a message, a timestamp, a verifier
              version and an evidence payload.
            </p>
            <pre>{`{
  "check_id": "hotelops.check.01",
  "status": "passed | failed | skipped | error",
  "message": "Health endpoint returned 200",
  "observed_at": "2026-12-11T12:00:00Z",
  "verifier_version": "1.0.0",
  "evidence": { "target": "lab-1", "http_status": 200, "duration_ms": 84 }
}`}</pre>
            <p className="muted">
              Checks are read-only by default. They have timeouts, output caps and an allow-list of
              targets. A check never touches a host you did not register.
            </p>
          </section>

          <section className="card">
            <h2>Evidence and truthfulness</h2>
            <ul className="list">
              <li>A passing check proves the check passed at that moment, nothing more.</li>
              <li>Your explanation is self-reported until a reviewer or rubric evaluates it.</li>
              <li>Active time comes from explicit sessions, never from calendar dates.</li>
              <li>No fabricated references, uptime, traffic or production experience.</li>
            </ul>
          </section>

          <section className="card">
            <h2>Safety rules</h2>
            <ul className="list">
              <li>Incidents run only on disposable lab targets you register.</li>
              <li>Every incident has consent, a duration cap, a kill switch and cleanup.</li>
              <li>No public IP, employer network or production system is a valid target.</li>
              <li>Secrets stay in local files and never in Git.</li>
            </ul>
          </section>

          <section className="card">
            <h2>API</h2>
            <table>
              <thead>
                <tr>
                  <th>Method</th>
                  <th>Path</th>
                  <th>Auth</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>GET</td>
                  <td>
                    <code>/health</code>
                  </td>
                  <td>no</td>
                </tr>
                <tr>
                  <td>GET</td>
                  <td>
                    <code>/ready</code>
                  </td>
                  <td>no</td>
                </tr>
                <tr>
                  <td>GET</td>
                  <td>
                    <code>/projects</code>
                  </td>
                  <td>no</td>
                </tr>
                <tr>
                  <td>GET</td>
                  <td>
                    <code>/projects/&#123;slug&#125;/checks</code>
                  </td>
                  <td>no</td>
                </tr>
                <tr>
                  <td>POST</td>
                  <td>
                    <code>/projects/&#123;slug&#125;/attempts</code>
                  </td>
                  <td>yes</td>
                </tr>
                <tr>
                  <td>GET</td>
                  <td>
                    <code>/attempts</code>
                  </td>
                  <td>yes</td>
                </tr>
              </tbody>
            </table>
            <p className="muted small">
              Interactive OpenAPI documentation is on the API service at port 8000, path /docs.
            </p>
          </section>
        </div>

        <aside>
          <div className="card side-card">
            <h3>Build status</h3>
            <ul className="facts">
              <li>
                <span>Accounts and sessions</span>
                <strong>done</strong>
              </li>
              <li>
                <span>Catalog and attempts</span>
                <strong>done</strong>
              </li>
              <li>
                <span>Check list per project</span>
                <strong>done</strong>
              </li>
              <li>
                <span>Verifier engine</span>
                <strong>in build</strong>
              </li>
              <li>
                <span>Evidence store</span>
                <strong>not started</strong>
              </li>
              <li>
                <span>Incident lab</span>
                <strong>not started</strong>
              </li>
              <li>
                <span>Portfolio export</span>
                <strong>not started</strong>
              </li>
            </ul>
          </div>
          <div className="card side-card">
            <h3>Next</h3>
            <p className="muted">
              Start with HotelOps: it has the most checks and the supplied application.
            </p>
            <Link href="/projects/hotelops" className="button-link">
              Open HotelOps
            </Link>
          </div>
        </aside>
      </div>
    </>
  );
}
