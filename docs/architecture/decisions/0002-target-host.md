# ADR 0002: A local Linux VM is the platform host

Date: 2026-12-11
Status: accepted

## Context

The specification says the local VM is the first target. The development Mac
has 16 GB RAM and plenty of disk. The lab VM has 8 vCPU, about 6 GB RAM and a
30 GB disk.

## Decision

The platform runs on a self-managed local Linux VM (Ubuntu 24.04) under a
normal user account, inside a Docker Compose stack.

## Consequences

- The Mac stays clean and the deployment matches the spec's local-first target.
- Disk is limited to 30 GB. Keep images pruned. Ollama, Prometheus and Grafana
  will need Compose profiles, not one big always-on stack.
- The VM may already run a system PostgreSQL on 127.0.0.1:5432. In that case the
  container database stays unexposed to avoid a port clash. Do not publish the
  database port on a host that already uses it.
