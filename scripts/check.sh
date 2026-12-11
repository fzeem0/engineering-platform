#!/usr/bin/env bash
# Probe API health, API readiness and the web UI. With --wait, retry for 120 seconds.
set -uo pipefail
cd "$(dirname "$0")/.."
read_env() { [ -f .env ] && grep -E "^$1=" .env | cut -d= -f2 || true; }
API_PORT="$(read_env API_PORT)"; API_PORT="${API_PORT:-8000}"
WEB_PORT="$(read_env WEB_PORT)"; WEB_PORT="${WEB_PORT:-3000}"
TRIES=1; SLEEP=0
if [ "${1:-}" = "--wait" ]; then TRIES=60; SLEEP=2; fi
code_of() { curl -s -o /dev/null -w '%{http_code}' "$1" 2>/dev/null || echo 000; }
for _ in $(seq 1 "$TRIES"); do
  h=$(code_of "http://127.0.0.1:${API_PORT}/health")
  r=$(code_of "http://127.0.0.1:${API_PORT}/ready")
  w=$(code_of "http://127.0.0.1:${WEB_PORT}/")
  if [ "$h" = "200" ] && [ "$r" = "200" ] && [ "$w" = "200" ]; then
    echo "PASS: api /health 200, api /ready 200, web / 200"
    exit 0
  fi
  [ "$SLEEP" -gt 0 ] && sleep "$SLEEP"
done
echo "FAIL: api/health=$h api/ready=$r web/=$w"; exit 1
