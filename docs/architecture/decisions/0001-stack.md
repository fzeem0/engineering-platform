# ADR 0001: Modular monolith with FastAPI, PostgreSQL and Compose

Date: 2026-12-11
Status: accepted

## Context

The specification requires a working vertical slice on one Linux VM, with
free and open-source tools, before any microservice split.

## Decision

- API: Python 3.12, FastAPI, SQLAlchemy 2.0 with psycopg 3, sync sessions.
- Database: PostgreSQL 16 in a container, data on a named volume.
- Migrations: Alembic from the first table.
- Packaging: Docker Compose. One command starts the stack.
- UI: Next.js later, in Phase 2.

## Consequences

- Simple to run and to reason about on a small VM.
- A worker service will be added when verification jobs need a queue.
- The image installs test and lint tools. This must be split before the image
  is used in production.
