"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import type { Project } from "../../lib";

export default function ProjectList({ projects }: { projects: Project[] }) {
  const [query, setQuery] = useState("");
  const [level, setLevel] = useState("all");

  const levels = useMemo(
    () => ["all", ...Array.from(new Set(projects.map((p) => p.level)))],
    [projects],
  );

  const visible = projects.filter((project) => {
    const matchesLevel = level === "all" || project.level === level;
    const text = `${project.title} ${project.description} ${project.slug}`.toLowerCase();
    return matchesLevel && text.includes(query.toLowerCase());
  });

  return (
    <>
      <div className="toolbar">
        <input
          type="search"
          placeholder="Search projects"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          aria-label="Search projects"
        />
        <div className="chips">
          {levels.map((item) => (
            <button
              key={item}
              type="button"
              className={item === level ? "chip chip-on" : "chip"}
              onClick={() => setLevel(item)}
            >
              {item === "all" ? "All levels" : item}
            </button>
          ))}
        </div>
      </div>

      <p className="muted">
        {visible.length} of {projects.length} projects
      </p>

      <div className="grid grid-2">
        {visible.map((project) => (
          <Link key={project.slug} href={`/projects/${project.slug}`} className="card card-link">
            <div className="card-top">
              <h3>{project.title}</h3>
              <span className="tag">v{project.version}</span>
            </div>
            <p className="muted">{project.description}</p>
            <p>
              <span className="tag">{project.level}</span>
              <span className="tag">{project.slug}</span>
            </p>
          </Link>
        ))}
      </div>
      {visible.length === 0 && <div className="card">No project matches that filter.</div>}
    </>
  );
}
