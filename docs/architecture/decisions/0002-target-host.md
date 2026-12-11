# ADR 0002: The UTM Linux VM is the platform host

Date: 2026-12-11
Status: accepted

## Context

The specification says the local VM is the first target. The macOS host has
16 GB RAM and plenty of disk. The VM has 8 vCPU, 5.8 GB RAM and 30 GB disk.

## Decision

The platform runs in the UTM VM `ubuntu01` (192.168.64.8) as user `os7`, in
`~/engineering-platform`.

## Consequences

- The Mac stays clean and the deployment matches the spec's local-first target.
- Disk is limited to 30 GB. Keep images pruned and never add heavy tooling to
  this VM. Ollama, Prometheus and Grafana will need Compose profiles.
- The VM has an existing system PostgreSQL on 127.0.0.1:5432. The container
  database stays unexposed to avoid a port clash.
