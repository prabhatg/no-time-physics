#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.lean *.smt2 *.md *.sha256 *.txt verify.sh "$tmp/"
cd "$tmp"
python3 predict.py > locked.json
sha256sum -c frozen.sha256
python3 evaluate.py > results.json
sha256sum -c primary.sha256
python3 closure.py > closure-lock.json
sha256sum -c second.sha256
python3 assess.py > closure-score.json
python3 audit.py > audit.log
python3 figure.py > comparison.svg
sha256sum -c MANIFEST.sha256
"${LEAN:-lean}" Witness.lean
python3 verify_z3.py
echo 'LAW-0086 replay verified both registrations, scalar split misses, phase twins and formal checks.'
