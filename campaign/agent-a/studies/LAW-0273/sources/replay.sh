#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 multiplet.sha256
python -B tests.py | diff -u tests.log -
python -B gauge.py | diff -u gauge.log -
if [ "${1:-}" != --skip-lean ]; then
  bash ../proof.sh Gauge | diff -u Gauge.log -
fi
test "$(grep -c 'depends on axioms' Gauge.log)" -eq 6
if grep -E 'sorryAx|error|warning' Gauge.log; then exit 1; fi
echo "Gauge cuts, external sources, tag degeneracies and cascade controls passed"
