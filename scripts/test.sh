#!/usr/bin/env bash
# Run pytest against the working tree with a throwaway database URL.
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose run --rm --no-deps -v "$PWD/apps/api:/app" \
  -e DATABASE_URL=postgresql+psycopg://unused:unused@127.0.0.1:1/unused \
  api pytest -p no:warnings
