# Project 02: ShopGrid: E-commerce Platform

Track: core infrastructure | Level: intermediate | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Deploy a multi-component shop application with a cache and a repeatable CI/CD pipeline.

## Technology set

- Python API
- PostgreSQL
- Redis
- Docker Compose
- Nginx
- HAProxy
- Jenkins
- Git
- pytest
- k6
- Prometheus
- Grafana

## What you build

- Build segmented services
- Configure database and cache
- Reverse proxy and load balancing
- Health and readiness checks
- Jenkins pipeline for lint, test, build, deploy
- Keep secrets outside the image
- Baseline load test
- Rollback procedure

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Checkout and API smoke tests
- Redis availability
- Database migration
- Pipeline passes
- Image version
- Rollback
- Baseline latency and error rate

## Incident pack (opt-in, isolated lab only)

- Traffic spike
- Redis outage
- Cache stale or miss storm
- Slow SQL
- DB connection exhaustion
- Failed pipeline
- Bad image rollout

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
