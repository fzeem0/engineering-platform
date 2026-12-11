#!/usr/bin/env bash
# Apply Ruff formatting and safe fixes to the working tree.
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose run --rm --no-deps --user "$(id -u):$(id -g)" \
  -v "$PWD/apps/api:/app" api ruff format --no-cache app tests migrations
docker compose run --rm --no-deps --user "$(id -u):$(id -g)" \
  -v "$PWD/apps/api:/app" api ruff check --fix --no-cache app tests migrations
