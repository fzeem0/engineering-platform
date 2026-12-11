import Link from "next/link";
import { redirect } from "next/navigation";
import { apiGet, type Attempt, type Me } from "../../lib";
import LogoutButton from "./logout";

export default async function DashboardPage() {
  const { status, data: user } = await apiGet<Me>("/auth/me");
  if (status === 401 || !user) redirect("/login");

  const { data: attempts } = await apiGet<Attempt[]>("/attempts");
  const rows = attempts ?? [];

  return (
    <>
      <h1>Dashboard</h1>
      <p className="muted">
        Signed in as {user.email}. <LogoutButton />
      </p>

      <div className="card">
        <h2>My attempts</h2>
        {rows.length === 0 ? (
          <p className="muted">
            No attempts yet. Pick a project from the <Link href="/">catalog</Link>.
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
                  <td>{attempt.state}</td>
                  <td>{new Date(attempt.started_at).toLocaleString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </>
  );
}
