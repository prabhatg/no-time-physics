#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 addendum.sha256 extension.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
lean Counts.lean | diff -u Counts.log -
test "$(wc -l < Counts.log)" -eq 33
if grep -Eq 'sorryAx|ofReduceBool|native' Counts.log;then exit 1;fi
echo 'VERIFIED 33 Lean results'
for file in model tail check cert;do
 python "$file.py" | diff -u "$file.log" -
 echo "VERIFIED $file"
done
test "$(grep -c ' unsat' cert.log)" -eq 21
test "$(grep -c ' sat' cert.log)" -eq 3
echo 'VERIFIED parent Z3 21 exclusions and 3 controls'
bash links/replay.sh | diff -u links/replay.log -
echo 'VERIFIED molecular kernel, score and modular tests'
bash optics/replay.sh | diff -u optics/checks.log -
echo 'VERIFIED optical quadrature, bounds and independent Arb enclosures'
bash feedback/replay.sh
python figure.py
cmp spectra.svg "$src/spectra.svg"
echo 'VERIFIED spectra figure. Physical transfer and external replication remain open.'
