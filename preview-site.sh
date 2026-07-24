#!/usr/bin/env bash

set -Eeuo pipefail

SITE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SERVER_PID=""

cleanup() {
  if [[ -n "${SERVER_PID}" ]] && kill -0 "${SERVER_PID}" 2>/dev/null; then
    kill "${SERVER_PID}" 2>/dev/null || true
    wait "${SERVER_PID}" 2>/dev/null || true
  fi
}

fail() {
  local status=$?
  cleanup
  printf '\nERROR: local website preview stopped (exit code %s).\n' "${status}" >&2
  printf 'Read the error above, correct the relevant content file, and run this script again.\n' >&2
  exit "${status}"
}

trap fail ERR
trap 'cleanup; printf "\nLocal preview stopped.\n"; exit 0' INT TERM
trap cleanup EXIT

cd "${SITE_ROOT}"

for command_name in quarto python3; do
  if ! command -v "${command_name}" >/dev/null 2>&1; then
    printf 'ERROR: required command "%s" is not installed or not available in PATH.\n' "${command_name}" >&2
    exit 1
  fi
done

printf '\n[1/3] Building the complete website...\n\n'
quarto render

if [[ ! -f "${SITE_ROOT}/_site/index.html" ]]; then
  printf 'ERROR: build completed without creating _site/index.html.\n' >&2
  exit 1
fi

PORT="$(
  python3 - <<'PY'
import socket

for candidate in range(4321, 4422):
    with socket.socket() as sock:
        try:
            sock.bind(("127.0.0.1", candidate))
        except OSError:
            continue
        print(candidate)
        break
else:
    raise SystemExit("No free local port found between 4321 and 4421")
PY
)"

URL="http://127.0.0.1:${PORT}/"

printf '\n[2/3] Build successful. Starting the local preview at:\n%s\n\n' "${URL}"
python3 -m http.server "${PORT}" \
  --bind 127.0.0.1 \
  --directory "${SITE_ROOT}/_site" &
SERVER_PID=$!

sleep 0.4
if ! kill -0 "${SERVER_PID}" 2>/dev/null; then
  wait "${SERVER_PID}"
fi

printf '[3/3] Opening the preview in the default browser...\n'
if command -v open >/dev/null 2>&1; then
  open "${URL}"
else
  printf 'Open this address manually: %s\n' "${URL}"
fi

printf '\nPreview is running. Press Ctrl+C to stop it.\n'
wait "${SERVER_PID}"
