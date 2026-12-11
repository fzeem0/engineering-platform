# Project 04: ConnectHub: Real-time Communication

Track: core infrastructure | Level: intermediate | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Deploy a real-time messaging workload and diagnose long-lived connection and network behaviour.

## Technology set

- WebSockets
- Python or Node service
- Redis
- PostgreSQL
- Nginx
- HAProxy
- Docker
- Prometheus
- Grafana
- Toxiproxy

## What you build

- WebSocket proxy headers and timeouts
- Connection limits
- Redis pub/sub or streams
- Database persistence
- Health checks
- Load test
- Connection and latency dashboards

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- WebSocket connect, send, receive
- Reconnect behaviour
- Proxy upgrade headers
- Message persistence
- Connection metrics
- Service health

## Incident pack (opt-in, isolated lab only)

- Network latency
- Packet loss
- Redis outage
- Connection flood within strict local caps
- Proxy timeout misconfiguration
- Worker restart
- Message backlog

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
