# Project 12: HighAvail: High Availability

Track: advanced | Level: advanced | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Build and test failover while understanding quorum, consistency and split-brain risk.

## Technology set

- HAProxy
- Keepalived
- PostgreSQL streaming replication
- PgBouncer
- Redis Sentinel
- WireGuard
- Ansible
- Prometheus
- Grafana

## What you build

- Create multiple local VMs if resources allow
- Load balancer VIP
- Database primary and replica
- Failover runbook
- Replication monitoring
- Controlled network partition tests
- Recovery and rejoin

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Health-based routing
- Failover observed
- Replication lag measured
- Data consistency checks
- Failback documented
- No unsupported split-brain claims

## Incident pack (opt-in, isolated lab only)

- Primary service loss
- Replica lag
- Network partition
- HAProxy backend down
- Sentinel failover
- VIP failover

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
