#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 revision.sha256 response.sha256 exchange.sha256
src=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r . "$work/study"
cd "$work/study"
export LAW_RAW="$work/raw"
for leaf in micro risk local; do bash "$leaf/replay.sh"; done
lean Count.lean | diff -u Count.log -
test "$(wc -l <Count.log)" -eq 30
if grep -Eq 'sorryAx|ofReduceBool|native' Count.log; then exit 1; fi
echo 'VERIFIED 30 Lean identities'
for name in variation scale reservoir volume exchange score refine events;do
 python "$name.py" >"$name.log"
 diff -u "$src/$name.log" "$name.log"
 echo "VERIFIED $name"
done
test "$(cat variation.log micro/audit.log risk/probability.log local/cones.log |grep -ic 'unsat')" -eq 44
rm outcomes.svg
python figures.py | diff -u "$src/sampling.log" -
cmp outcomes.svg "$src/outcomes.svg"
echo 'VERIFIED 44 Z3 checks and 917504 path decisions. Model frequencies only. Microscopic origin, conserved fluctuations and emergence open.'
