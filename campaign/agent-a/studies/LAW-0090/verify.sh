#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.lean *.smt2 *.md *.txt *.sha256 verify.sh "$tmp/"
cd "$tmp"
python3 forecast.py >locked.json
sha256sum -c frozen.sha256
python3 evolve.py >observed.json
python3 score.py >score.log
python3 larger.py >large-lock.json
sha256sum -c second.sha256
python3 testmemory.py >large-results.json
python3 audit.py >audit.log
python3 plot.py >comparison.svg
"${LEAN:-lean}" Finite.lean
python3 verify_z3.py >solver.log
sha256sum -c MANIFEST.sha256
