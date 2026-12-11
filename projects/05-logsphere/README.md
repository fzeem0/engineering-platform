# Project 05: LogSphere: Centralized Logging

Track: core infrastructure | Level: intermediate | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Build a log pipeline and operate retention, indexing, search and capacity.

## Technology set

- OpenSearch or Elasticsearch
- Fluent Bit
- Logstash optional
- Kibana or OpenSearch Dashboards
- OpenTelemetry Collector
- Docker
- Prometheus
- Grafana
- Loki optional

## What you build

- Collect application and system logs
- Parse structured JSON
- Enrich labels
- Route and index
- Retention policy
- Dashboards and alerts
- Protect sensitive fields
- Capacity estimate
- Backup and recovery plan

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Log ingestion test
- Searchable event
- Parsing correctness
- Retention policy
- Alert when pipeline is down
- Redaction test
- Disk usage alert

## Incident pack (opt-in, isolated lab only)

- Log burst
- Indexer unavailable
- Disk threshold
- Malformed log payload
- Collector stopped
- Indexing latency
- Retention misconfiguration

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
