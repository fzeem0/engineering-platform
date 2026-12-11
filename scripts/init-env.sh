#!/usr/bin/env bash
# Create .env with a random database password. Does not overwrite an existing .env.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ -f .env ]; then
  echo ".env already exists; not changed"
  exit 0
fi
PW="$(openssl rand -hex 16)"
USER_NAME="platform"
DB_NAME="platform"
cat > .env <<CFG
POSTGRES_USER=$USER_NAME
POSTGRES_PASSWORD=$PW
POSTGRES_DB=$DB_NAME
DATABASE_URL=postgresql+psycopg://$USER_NAME:$PW@db:5432/$DB_NAME
API_PORT=8000
WEB_PORT=3000
ENVIRONMENT=development
LOG_LEVEL=INFO
CFG
chmod 600 .env
echo ".env created"
