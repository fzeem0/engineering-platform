#!/usr/bin/env bash
# One command start: build, start the stack, wait for health and readiness.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -f .env ] || ./scripts/init-env.sh
docker compose up -d --build
./scripts/check.sh --wait
