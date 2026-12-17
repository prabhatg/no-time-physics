#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 extra.sha256
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
g++ -O3 -std=c++17 -ffp-contract=off -Wall vacuum.cpp -o "$scratch/vac"
cp grid.py refine.py wide.py observables.py figure.py "$scratch/"
(
 cd "$scratch"
 python grid.py ./vac > grid.log
 python observables.py > observables.log
 python figure.py > figure.svg
 python refine.py ./vac > refine.log
 python wide.py ./vac > wide.log
) &
grid=$!
bash scale/replay.sh "$@" > "$scratch/scale" &
low=$!
bash scalar/replay.sh "$@" > "$scratch/scalar" &
s=$!
if [[ "${1:-}" == --skip-lean ]]; then
  echo "Partial replay, Lean compilation skipped."
else
  : "${MATHLIB_ROOT:?supply built Mathlib 4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean --version
  lean -j2 Vacuum.lean | diff -u Vacuum.log -
fi
test "$(grep -c axioms Vacuum.log)" -eq 21
if grep -E 'warning:|error:|sorryAx' Vacuum.log;then exit 1;fi
python check.py |diff -u check.log -
test "$(grep -c ' unsat$' check.log)" -eq 13
test "$(grep -c ' sat$' check.log)" -eq 3
for part in network records portal bias light asymptotic;do bash "$part/replay.sh" "$@";done
wait "$s"
cat "$scratch/scalar"
wait "$grid"
wait "$low"
cat "$scratch/scale"
for f in grid.log path.csv sections.csv spectrum.csv refine.log wide.log observables.log figure.svg;do
 diff -q "$f" "$scratch/$f"
done
echo "Verified 41 vacuum runs, scalar response, anomalies, entropy capacity and numerical diagnostics"
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0250 replay passed ${1:-including Lean}"
