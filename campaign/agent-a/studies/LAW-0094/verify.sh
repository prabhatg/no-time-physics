#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp *.py *.cpp *.md *.txt *.lean *.smt2 *.sha256 verify.sh "$t/"
cd "$t"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python forecast.py > locked.json
sha256sum -c frozen.sha256
python timed.py 17
python timed.py 18
python score.py > scores.log
sha256sum -c second.sha256
python extremes.py > extremes.log
python audit.py > audit.log
sha256sum -c third.sha256
g++ -std=c++17 -O3 -fPIC -shared -ffp-contract=off step.cpp -o step.so
python bounded.py > lattice.log
python diagnostic.py > diagnostic.log
python figure.py > arrival.svg
lean Arrival.lean
z3 arrival.smt2 > solver.log
test "$(grep -cx sat solver.log)" = 3
test "$(grep -cx unsat solver.log)" = 8
sha256sum -c MANIFEST.sha256
