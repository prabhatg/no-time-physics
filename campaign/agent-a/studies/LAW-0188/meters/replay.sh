#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=..
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sha256sum -c freeze.sha256
sha256sum -c follow.sha256
lean Bounds.lean
python guard.py >"$work/guard.log"
diff -u guard.log "$work/guard.log"
python meters.py "$work/rows"
sha256sum "$work/rows" | cut -d' ' -f1 | diff -u rows.sha256 -
python score.py "$work/rows" >"$work/scores.log"
diff -u scores.log "$work/scores.log"
python theory.py >"$work/theory.log"
diff -u theory.log "$work/theory.log"
echo 'Verified clocks and rulers'
