#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extra.sha256 stress.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp parent.cpp cohorts.cpp refine.py "$d/"
(cd "$d"; python refine.py; for name in cohorts refined; do g++ -O3 -std=c++17 -ffp-contract=off "$name.cpp" -o "$name";done; ./cohorts >runs.log; ./refined >refined.log 2>paths.log) & p=$!
if [[ ${1:-} != --skip-lean ]]; then
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
lean -j2 Cohort.lean |diff -u Cohort.log -
fi
! grep -E 'sorryAx|error:' Cohort.log
wait "$p"
for f in runs.log refined.log paths.log refined.cpp;do diff -q "$f" "$d/$f";done
python check.py |diff -u check.log -
echo KINETIC_OK
