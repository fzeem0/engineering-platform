import Link from "next/link";
import { notFound } from "next/navigation";
import { apiGet, type ProjectDetail } from "../../../lib";
import StartAttempt from "./start-attempt";

export default async function ProjectPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const { status, data: project } = await apiGet<ProjectDetail>(`/projects/${slug}`);
  if (status === 404) notFound();
  if (!project) return <div className="card">Project could not be loaded.</div>;

  return (
    <>
      <p className="muted">
        <Link href="/">Projects</Link> / {project.slug}
      </p>
      <h1>{project.title}</h1>
      <p>{project.description}</p>
      <div className="card">
        <p>
          <span className="tag">{project.level}</span>
          <span className="tag">version {project.version}</span>
          <span className="tag">verifier {project.verifier_version}</span>
        </p>
        <h2>Brief</h2>
        <p>{project.spec}</p>
        <h2>Prerequisites</h2>
        <p>{project.prerequisites}</p>
        <StartAttempt slug={project.slug} />
      </div>
    </>
  );
}
