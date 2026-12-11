import { apiGet, type Project } from "../../lib";
import ProjectList from "./project-list";

export default async function ProjectsPage() {
  const { data: projects } = await apiGet<Project[]>("/projects");

  return (
    <>
      <p className="eyebrow">Catalog</p>
      <h1>Engineering projects</h1>
      <p className="muted">
        Fifteen projects from foundation to multi-cloud. Each one ships with a brief, a supplied
        workload and deterministic acceptance checks.
      </p>
      <ProjectList projects={projects ?? []} />
    </>
  );
}
