import Link from "next/link";
import { apiGet, type Project } from "../lib";

export default async function HomePage() {
  const { data: projects } = await apiGet<Project[]>("/projects");
  const rows = projects ?? [];

  return (
    <>
      <h1>Engineering projects</h1>
      <p className="muted">
        Build real infrastructure. Each milestone is checked by code, not by opinion.
      </p>

      {rows.length === 0 && <div className="card">No published projects yet.</div>}

      {rows.map((project) => (
        <div className="card" key={project.slug}>
          <h2>
            <Link href={`/projects/${project.slug}`}>{project.title}</Link>
          </h2>
          <p className="muted">{project.description}</p>
          <span className="tag">{project.level}</span>
          <span className="tag">version {project.version}</span>
        </div>
      ))}
    </>
  );
}
