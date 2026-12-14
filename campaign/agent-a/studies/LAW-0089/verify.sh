#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.lean *.smt2 *.md *.txt *.sha256 verify.sh "$tmp/"
cd "$tmp"
python3 balance.py >locked.json
sha256sum -c frozen.sha256
python3 timed.py >direct.json
python3 score.py >scores.log
python3 extension.py >future.json
sha256sum -c second.sha256
python3 assess.py >challenge.json
python3 audit.py >audit.log
python3 plot.py >comparison.svg
"${LEAN:-lean}" Order.lean
python3 verify_z3.py >solver.log
sha256sum -c MANIFEST.sha256
