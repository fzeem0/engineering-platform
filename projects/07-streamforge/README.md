# Project 07: StreamForge: Distributed Event Processing

Track: advanced | Level: advanced | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Operate an event-driven pipeline and diagnose lag, durability and broker or consumer issues.

## Technology set

- Kafka in KRaft mode
- Kafka UI optional
- Python producers and consumers
- PostgreSQL
- Redis optional
- Docker or Kubernetes
- Prometheus exporters
- Grafana

## What you build

- Deploy brokers for the available resources
- Topics, partitions, retention
- Producers and consumer groups
- Retries and dead-letter strategy
- Schema and version discipline
- Lag monitoring
- Recovery plan

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Publish and consume test
- Consumer group lag
- Restart durability
- Retention behaviour
- Duplicate and idempotency test
- Alert when lag exceeds threshold

## Incident pack (opt-in, isolated lab only)

- Consumer lag
- Broker unavailable
- Disk pressure
- Consumer crash
- Poison message
- Excessive DB writes
- Partition imbalance

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
