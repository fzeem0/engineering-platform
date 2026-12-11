# Project 03: LedgerCore: Financial Transaction System

Track: core infrastructure | Level: intermediate | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Deploy a transaction-processing system that shows data integrity, backups, security and recovery.

## Technology set

- PostgreSQL
- PgBouncer
- Redis
- RabbitMQ
- TLS
- OpenSSL
- Ansible
- Docker
- pgBackRest
- Prometheus

## What you build

- Least privilege roles
- Connection pooling
- Message queue
- Transaction idempotency
- Backup schedule
- Restore drill
- TLS
- Audit logs
- Secrets management
- Recovery documentation

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Transaction consistency tests
- Role privilege tests
- Queue processing
- Backup integrity
- Restore into a clean database
- Connection pool behaviour
- TLS check

## Incident pack (opt-in, isolated lab only)

- DB unavailable
- Connection exhaustion
- Queue backlog
- Worker crash
- Invalid credentials
- Slow query
- Backup failure

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
