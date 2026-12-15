#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 uncertainty.sha256 stop.sha256 refine.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python -B probe.py "$tmp" > "$tmp/probe.log"
python -B audit.py > "$tmp/audit.log"
python -B trigger.py > "$tmp/trigger.log"
for f in trigger.log ticks.tsv arrival.tsv probe.log audit.log; do cmp "$tmp/$f" "$f"; done
echo 'Transfer clock and arrival histories reproduced'
