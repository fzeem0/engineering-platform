# Project 01: HotelOps: Hotel Management Infrastructure

Track: core | Level: foundation | Verifier version: 0.1.0
Status: specification ready. Starter app: available.

## Purpose

Deploy a production-style hotel room and booking application. The platform supplies the Flask application source; you own all infrastructure.

## Technology set

- Python/Flask
- Gunicorn
- PostgreSQL
- Docker
- Docker Compose
- Nginx
- Linux
- Git
- Ansible
- DNS
- IPv4/IPv6
- TLS
- Prometheus
- Grafana
- Node Exporter
- pytest

## What you build

- Provision a Linux VM and harden SSH, users and firewall
- Configure the app environment
- Deploy PostgreSQL with persistent storage and backup
- Build the app image
- Deploy the Compose stack
- Configure Nginx as reverse proxy
- Map DNS or /etc/hosts
- Issue TLS for the lab
- Automate with Ansible
- Add metrics and dashboards
- Test backup and restore

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- App health endpoint
- Nginx upstream response
- Database connectivity
- Persistent data after restart
- TLS chain and expiry
- Backup restore
- Ansible idempotence
- Prometheus target up
- Grafana dashboard

## Incident pack (opt-in, isolated lab only)

- DB unavailable
- Invalid DB credentials
- Disk pressure from logs
- Nginx upstream error
- App process crash
- Wrong DNS record
- Certificate expiry simulation
- Container restart loop

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
