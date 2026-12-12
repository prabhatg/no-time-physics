#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.lean *.smt2 *.md *.txt *.sha256 verify.sh "$tmp/"
cd "$tmp"
python3 predict.py
sha256sum -c frozen.sha256
python3 evolve.py
python3 score.py >scores.log
python3 future.py >future.json
sha256sum -c second.sha256
python3 battery_test.py >battery-data.json
python3 battery_score.py >battery.log
python3 corrected.py >fresh.json
sha256sum -c third.sha256
python3 fresh_test.py >fresh.log
python3 audit.py >audit.log
python3 account.py >account.log
python3 plot.py >comparison.svg
"${LEAN:-lean}" Loop.lean
python3 verify_z3.py >solver.log
sha256sum -c MANIFEST.sha256
