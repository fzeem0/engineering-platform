import { cookies } from "next/headers";

export const API_URL = process.env.API_URL ?? "http://api:8000";

export type Project = {
  slug: string;
  title: string;
  description: string;
  level: string;
  version: string;
};

export type ProjectDetail = Project & {
  spec: string;
  prerequisites: string;
  verifier_version: string;
};

export type Check = { id: string; description: string; implemented: boolean };

export type Attempt = {
  id: string;
  project: string;
  project_title: string;
  version: string;
  state: string;
  started_at: string;
};

export type Me = { id: string; email: string; role: string };

async function cookieHeader(): Promise<Record<string, string>> {
  const jar = await cookies();
  const token = jar.get("platform_session")?.value;
  return token ? { cookie: `platform_session=${token}` } : {};
}

export async function apiGet<T>(path: string): Promise<{ status: number; data: T | null }> {
  try {
    const response = await fetch(`${API_URL}${path}`, {
      headers: await cookieHeader(),
      cache: "no-store",
    });
    if (!response.ok) return { status: response.status, data: null };
    return { status: response.status, data: (await response.json()) as T };
  } catch {
    return { status: 0, data: null };
  }
}

export function levelLabel(level: string): string {
  return level.charAt(0).toUpperCase() + level.slice(1);
}

export type CheckRun = {
  check_id: string;
  status: string;
  detail: string;
  duration_ms: number;
};

export type VerifyResult = {
  batch_id: string;
  target_url: string;
  ran_at: string;
  results: CheckRun[];
};

export type EvidenceItem = {
  id: string;
  title: string;
  kind: string;
  sha256: string;
  size: number;
  created_at: string;
};
