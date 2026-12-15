#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 bridge.sha256 gate.sha256 followup.sha256 wire.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
lean Induced.lean | diff -u Induced.log -
test "$(wc -l < Induced.log)" -eq 43
if grep -Eq 'sorryAx|ofReduceBool|native' Induced.log; then exit 1;fi
echo 'VERIFIED 43 Lean results'
for file in cert ledger sphere gate cone wire cells contact correction;do
 python "$file.py" | diff -u "$file.log" -
 echo "VERIFIED $file"
done
python figure.py
for file in weights.svg orders.tsv wire.dat phase.dat;do cmp "$file" "$src/$file"; done
for dir in replica orders orders/local polarization polarization/ruler; do bash "$dir/replay.sh";done
test "$(cat cert.log */*.log|grep -c ' unsat$')" -eq 48
test "$(cat cert.log */*.log|grep -c ' sat$')" -eq 7
echo 'VERIFIED Z3 48 exclusions and 7 controls'
echo 'VERIFIED 407 ordered cases, 72 wire diamonds, 1280 fixed counts and all archived comparisons'
