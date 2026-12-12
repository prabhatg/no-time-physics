#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.lean *.smt2 *.md *.sha256 *.txt verify.sh "$tmp/"
cd "$tmp"
python3 calibrate.py >ports.json
python3 predict.py >locked.json
sha256sum -c frozen.sha256
python3 evaluate.py >results.json
python3 summary.py >scores.log
python3 audit.py >audit.log
python3 plot.py >comparison.svg
"${LEAN:-lean}" Loops.lean
python3 verify_z3.py >solver.log
sha256sum -c MANIFEST.sha256
