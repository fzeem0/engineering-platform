# HotelOps starter application

Flask service for the HotelOps project. These routes exist:

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | liveness, no database |
| GET | `/ready` | readiness, runs `select 1` |
| GET | `/rooms` | list rooms |
| GET | `/bookings` | list bookings |
| POST | `/bookings` | create a booking |

## Environment

| Variable | Meaning |
|---|---|
| `DATABASE_URL` | PostgreSQL URL, for example `postgresql://hotel:secret@db:5432/hotelops` |
| `PORT` | port for the development server, default 5000 |

## Run locally for a quick look

```bash
pip install -r requirements.txt
DATABASE_URL=postgresql://... python app.py
```

## Build the image

```bash
docker build -t hotelops:0.1.0 .
```

## What you supply

The database, the proxy, TLS, backups, monitoring, the Ansible automation and
the checks. The application is not yours to redesign. It is a fixed workload.
