#!/usr/bin/env bash
set -euo pipefail
python3 content/build.py
python3 -m http.server 8791 --bind 127.0.0.1 --directory web > /tmp/antt-reader-http.log 2>&1 &
server_pid=$!
trap 'kill "$server_pid" 2>/dev/null || true' EXIT
node tests/browser.mjs
