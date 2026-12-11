#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose run --rm --no-deps api ruff check app tests migrations
docker compose run --rm --no-deps api ruff format --check app tests migrations
