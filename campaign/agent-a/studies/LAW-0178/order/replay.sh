#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c freeze.sha256
sha256sum -c attack.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export OPENBLAS_NUM_THREADS=1
python -B test.py "$tmp/raw.jsonl" >"$tmp/results.log"
cmp raw.jsonl "$tmp/raw.jsonl"
cmp results.log "$tmp/results.log"
python -B challenge.py "$tmp/raw.jsonl" >"$tmp/challenge.log"
cmp challenge.log "$tmp/challenge.log"
echo 'Clock, order and adversarial profile replay passed'
