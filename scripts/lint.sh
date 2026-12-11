#!/usr/bin/env bash
# Lint and format check against the working tree, as the current user.
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose run --rm --no-deps --user "$(id -u):$(id -g)" \
  -v "$PWD/apps/api:/app" api ruff check --no-cache app tests migrations
docker compose run --rm --no-deps --user "$(id -u):$(id -g)" \
  -v "$PWD/apps/api:/app" api ruff format --check --no-cache app tests migrations
