#!/usr/bin/env bash
# Probe /health and /ready. With --wait, retry for 120 seconds.
set -uo pipefail
cd "$(dirname "$0")/.."
PORT="${API_PORT:-8000}"
[ -f .env ] && PORT="$(grep -E '^API_PORT=' .env | cut -d= -f2 || echo 8000)"
BASE="http://127.0.0.1:${PORT}"
TRIES=1; SLEEP=0
if [ "${1:-}" = "--wait" ]; then TRIES=60; SLEEP=2; fi
code_of() { curl -s -o /tmp/body.$$ -w '%{http_code}' "$1" 2>/dev/null || echo 000; }
for i in $(seq 1 "$TRIES"); do
  h=$(code_of "$BASE/health"); r=$(code_of "$BASE/ready")
  if [ "$h" = "200" ] && [ "$r" = "200" ]; then
    echo "health: $(cat /tmp/body.$$)"; echo "PASS: /health 200 and /ready 200"; rm -f /tmp/body.$$; exit 0
  fi
  [ "$SLEEP" -gt 0 ] && sleep "$SLEEP"
done
echo "FAIL: /health=$h /ready=$r"; echo "body: $(cat /tmp/body.$$ 2>/dev/null)"; rm -f /tmp/body.$$; exit 1
