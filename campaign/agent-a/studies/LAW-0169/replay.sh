#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 expansion.sha256 coupling.sha256 excess.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
lean OneCount.lean |diff -u OneCount.log -
test "$(wc -l <OneCount.log)" -eq 34
if grep -Eq 'sorryAx|ofReduceBool|native' OneCount.log; then exit 1; fi
echo 'VERIFIED 34 Lean identities'
for section in chain diffusion wall; do bash "$section/replay.sh"; done
for name in constraints scale joint ruler shared checksign; do
 python "$name.py" |diff -u "$name.log" -
 echo "VERIFIED $name"
done
python figure.py
cmp scales.svg "$src/scales.svg"
cmp blocks.csv "$src/blocks.csv"
cmp same.csv "$src/same.csv"
cmp repeat.csv "$src/repeat.csv"
test "$(cat constraints.log */*.log|grep -ic unsat)" -eq 33
echo 'VERIFIED 33 exclusions and 5 witnesses in Z3, 576 shared sets, 8192 repeats, 200000 ruler cases. No microscopic stress or emergence conclusion.'
