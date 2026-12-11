# Project 14: DataMesh: Data Infrastructure

Track: advanced | Level: advanced | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Operate a batch and stream data pipeline with object storage, orchestration and data-quality checks.

## Technology set

- PostgreSQL
- Kafka
- Debezium
- MinIO
- Airflow
- Spark local mode
- Prometheus
- Grafana
- OpenTelemetry

## What you build

- Ingest source data
- CDC pipeline
- Object storage zones
- Scheduled transformation
- Schema evolution
- Retries
- Data-quality assertions
- Lineage and run logs
- Backup and replay

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Pipeline completes
- CDC event arrives
- Schema check
- Idempotent replay
- Data-quality rule catches a bad fixture
- Failed job alert
- Object restore test

## Incident pack (opt-in, isolated lab only)

- Consumer backlog
- Failed ETL
- Schema incompatibility
- MinIO unavailable
- Disk pressure
- Malformed fixture
- Duplicate events

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
