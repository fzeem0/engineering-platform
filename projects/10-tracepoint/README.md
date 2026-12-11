# Project 10: TracePoint: Full Observability

Track: advanced | Level: advanced | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Implement metrics, logs and distributed traces with useful correlation and actionable alerts.

## Technology set

- OpenTelemetry SDK and Collector
- Prometheus
- Alertmanager
- Grafana
- Loki
- Tempo or Jaeger
- Node Exporter
- cAdvisor

## What you build

- Instrument the app
- Collect metrics, logs and traces
- Propagate trace IDs
- Build RED and USE dashboards
- Define an SLO and an alert
- Test alert routing
- Control cardinality and retention

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Trace spans visible
- Trace and log correlation
- Metrics scraped
- Alert fires and resolves
- Dashboard documents the SLO
- Missing telemetry detected

## Incident pack (opt-in, isolated lab only)

- Collector stopped
- Exporter target down
- Trace sampling misconfigured
- High-cardinality labels
- Broken alert rule
- Artificial latency

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
