#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c MANIFEST.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.lean *.smt2 *.md *.sha256 "$tmp"
cd "$tmp"
python3 register.py > locked.json
sha256sum -c frozen.sha256
python3 score.py > raw-score.json
mv outcomes.json raw.json
python3 corrected.py > correction.json
python3 audit_score.py > score.json
sha256sum -c diagnostic.sha256
python3 bound.py > locked2.json
sha256sum -c second.sha256
python3 evaluate.py > results.json
python3 residual_check.py > residual.log
python3 echo.py > locked3.json
sha256sum -c third.sha256
python3 evaluate_echo.py > echo-score.json
python3 audit.py > audit.log
python3 plot.py > comparison.svg
sha256sum -c final.sha256
"${LEAN:-lean}" Return.lean
python3 verify_z3.py
echo 'LAW-0084 verified all registrations, preserved misses, reconstructed samples and formal checks.'
