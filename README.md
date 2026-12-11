# Engineering Platform

Local build of the DevOps engineering assessment platform described in
`DevOps_Engineering_Platform_Master_Specification`. Free and open-source only.
No paid service is needed.

Status: Phase 0, Phase 1 and Phase 2 (first vertical slice) are done.

## One command start

```bash
./scripts/up.sh
```

It creates `.env` with a random database password, builds the images, starts
the stack and waits until the API and the web UI both answer with HTTP 200.

Then open http://127.0.0.1:3000 and register an account.

From your Mac, forward the ports first:

```bash
ssh -N -L 3000:127.0.0.1:3000 -L 8000:127.0.0.1:8000 utm
```

## Commands

| Command | What it does |
|---|---|
| `./scripts/up.sh` | Build, start and wait for health |
| `./scripts/check.sh` | Probe API health, API readiness and web UI once |
| `./scripts/test.sh` | Run pytest inside the API image |
| `./scripts/lint.sh` | Run Ruff check and format check |
| `docker compose ps` | Show service state |
| `docker compose logs -f api` | Follow API logs (JSON) |
| `docker compose down` | Stop the stack, keep data |
| `docker compose down -v` | Stop the stack and delete the database volume |

## Projects

The 15 projects from the specification live in `projects/`. Each one has its own
folder with `README.md` (spec), `meta.json`, `starter/` (supplied app),
`infra/` (your deployment files) and `verify/checks.json` (the acceptance checks).
See `projects/README.md` for the index.

Your own per-project working folders are in `labs/`, which Git ignores.

## Services

| Service | Role | Address |
|---|---|---|
| `db` | PostgreSQL 16, data on the `pgdata` volume | internal only |
| `migrate` | Runs `alembic upgrade head` once | - |
| `seed` | Inserts HotelOps 1.0.0 once, idempotent | - |
| `api` | FastAPI, non-root user | 127.0.0.1:8000 |
| `web` | Next.js UI, non-root user | 127.0.0.1:3000 |

The database port is not published because a system PostgreSQL already uses
5432 on this host. Use `docker compose exec db psql -U platform` instead.

## API

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | `/health` | no | Liveness, no database access |
| GET | `/ready` | no | Readiness, runs `select 1` |
| POST | `/auth/register` | no | Create account, starts a session |
| POST | `/auth/login` | no | Start a session |
| POST | `/auth/logout` | yes | Delete the session and clear the cookie |
| GET | `/auth/me` | yes | Current user |
| GET | `/projects` | no | Published catalog |
| GET | `/projects/{slug}` | no | Project detail and pinned version |
| POST | `/projects/{slug}/attempts` | yes | Start an attempt, idempotent |
| GET | `/attempts` | yes | My attempts |

OpenAPI documentation: http://127.0.0.1:8000/docs

The web app calls the API through a same-origin proxy (`/api/*`), so the
session cookie stays HttpOnly and SameSite=Lax.

## Auth model

- Passwords hashed with Argon2id (`argon2-cffi`), 10 character minimum.
- Sessions: random 32 byte token, only its SHA-256 hash is stored in the
  `sessions` table, 12 hour expiry, HttpOnly cookie.
- Roles: `learner` by default. No admin UI yet.

## Verification and evidence

`POST /projects/{slug}/verify` with `{"target_url": "http://host.docker.internal:8081"}`
runs every check that has a runnable definition and stores one `check_runs` row per
check. Checks are declarative HTTP probes in `projects/*/verify/checks.json`:

```json
{"kind": "http", "request": {"path": "/health", "expect_status": 200, "expect_body_contains": "ok"}}
```

Supported predicates: `expect_status`, `expect_body_contains`, `expect_header` (regex).
Only `http` and `https` targets are allowed; cloud metadata addresses are blocked, and
the verifier never runs shell commands from a check file. Checks without a definition
are reported as `skipped`, never as a pass.

`POST /projects/{slug}/evidence` stores text proof (`note`, `output`, `log`, `link`).
Passwords, tokens, access keys and private keys are redacted first, and a SHA-256 hash
of the stored text is kept. `GET` on the same path lists the items.

## Web pages

| Path | Purpose |
|---|---|
| `/` | landing: what the platform is, how it works, principles |
| `/projects` | catalog with search and level filter |
| `/projects/{slug}` | brief, prerequisites, milestones, acceptance checks, incident lab, evidence, attempt |
| `/docs` | how verification works, evidence rules, safety rules, API table |
| `/portfolio` | verified vs self-reported, attempts, export status |
| `/login`, `/register` | account screens |
| `/dashboard` | attempts table |

Sections that are not built yet say so in the page. The check list is real: it is
seeded from `projects/*/verify/checks.json`.

## Layout

```
apps/api/            FastAPI app, Alembic migrations, pytest
apps/web/            Next.js app (App Router, TypeScript)
docs/architecture/   ADRs
scripts/             Local commands
docker-compose.yml   Local stack
```

## Data

Tables: `projects`, `project_versions`, `users`, `sessions`,
`project_attempts`. Seeded catalog: HotelOps 1.0.0.

## Known limits of this phase

- No CSRF token yet. Cookie is SameSite=Lax, which blocks cross-site POST from
  a browser form, but a token must be added before any non-local deployment.
- No login rate limiting.
- Cookie is not `Secure` because the local stack is plain HTTP.
- No milestone or evidence tables yet (Phase 3 and 4).
- API and test dependencies share one requirements file.
- No email verification, no password reset.
