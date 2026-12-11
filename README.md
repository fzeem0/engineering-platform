# Engineering Platform

Local build of the DevOps engineering assessment platform described in
`DevOps_Engineering_Platform_Master_Specification`. This repository currently
covers Phase 0 and Phase 1: repository skeleton, FastAPI API with health and
readiness endpoints, PostgreSQL, Alembic migrations, repeatable seed data and
Docker Compose.

Free and open-source only. No paid service is needed.

## Requirements

- Linux host or VM with Docker Engine (tested on Ubuntu 24.04, Docker 29)
- Docker Compose v2.20 or newer (`docker compose`, not `docker-compose`)
- `curl` and `openssl`
- About 1 GB RAM and 2 GB disk for the MVP stack

## One command start

```bash
./scripts/up.sh
```

This script creates `.env` with a random database password, builds the image,
starts the stack and waits until `/health` and `/ready` both return HTTP 200.

## Commands

| Command | What it does |
|---|---|
| `./scripts/up.sh` | Build, start and wait for health |
| `./scripts/check.sh` | Probe `/health` and `/ready` once |
| `./scripts/test.sh` | Run pytest inside the image |
| `./scripts/lint.sh` | Run Ruff check and format check |
| `docker compose ps` | Show service state |
| `docker compose logs -f api` | Follow API logs (JSON) |
| `docker compose down` | Stop the stack, keep data |
| `docker compose down -v` | Stop the stack and delete the database volume |

## Endpoints

- `GET /health` liveness, does not touch the database
- `GET /ready` readiness, runs `select 1` against PostgreSQL
- `GET /docs` OpenAPI documentation

## Services

| Service | Role |
|---|---|
| `db` | PostgreSQL 16, data on the `pgdata` volume, not published to the host |
| `migrate` | Runs `alembic upgrade head` once |
| `seed` | Inserts the HotelOps project and version 1.0.0 once, idempotent |
| `api` | FastAPI on 127.0.0.1:8000, runs as a non-root user |

The database port is not published because a system PostgreSQL already uses
5432 on this host. Use `docker compose exec db psql` instead.

## Secrets

`.env` holds the database password and is ignored by Git. Only `.env.example`
with placeholders is committed.

## Layout

```
apps/api/            FastAPI application, migrations and tests
docs/architecture/   ADRs
scripts/             Local commands
docker-compose.yml   Local stack
```

## Known limits of this phase

- No web UI yet (Phase 2).
- No authentication yet (Phase 2).
- API and test dependencies share one requirements file; split them when the
  dependency count grows.
