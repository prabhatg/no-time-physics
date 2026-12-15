#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c frozen.sha256
sha256sum -c rival.sha256
python3 -B test.py "$tmp/audit.jsonl" > "$tmp/results.log"
python3 -B rival.py > "$tmp/rival.log"
for name in audit.jsonl results.log rival.log; do
  cmp "$name" "$tmp/$name"
done
echo 'LAW-0177 neutral records and rival checks reproduced'
