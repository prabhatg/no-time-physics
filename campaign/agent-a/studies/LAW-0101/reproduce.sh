#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c locked.sha256 transfer.sha256 gauge.sha256 clock.sha256
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off gauge.cpp -o "$work/gauge"
"$work/gauge" > "$work/sample"
gzip -n -9 -c "$work/sample" > gauge.samples.gz
python gauge.py "$work/sample" > gauge.log
python moments.py "$work/sample" > moments.log
for f in quantum twist relational memory thermal growth; do
    python "$f.py" > "$f.log"
done
lean Sector.lean > lean.log
if grep -q sorryAx lean.log; then exit 1; fi
test "$(grep -c '^.Volume\.' lean.log)" = 18
z3 checks.smt2 > solver.log
test "$(grep -cx unsat solver.log)" = 11
test "$(grep -cx sat solver.log)" = 3
if grep -E 'unknown|error' solver.log; then exit 1; fi
python figure.py
