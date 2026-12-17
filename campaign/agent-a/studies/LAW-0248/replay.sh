#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
if [[ "${1:-}" == --skip-lean ]]; then
  echo "Partial replay, Lean compilation skipped."
else
  : "${MATHLIB_ROOT:?supply built Mathlib 4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean --version
  for name in Exit Tail;do lean -j2 "$name.lean" | diff -u "$name.log" -;done
  ! grep -E 'warning:|error:|sorryAx' Exit.log Tail.log || exit 1
  echo 'Verified exit, entropy and cold transport algebra'
fi
bash overlap/replay.sh "$@" > "$scratch/overlap" &
o=$!
bash pressure/replay.sh "$@" > "$scratch/pressure" &
p=$!
cp flow.py heat.py scan.py continue.py diagnostics.py figure.py *.csv "$scratch/"
g++ -O3 -fPIC -std=c++17 -shared propagate.cpp -o "$scratch/propagate.so"
(
 cd "$scratch"
 python scan.py > scan.log
 python continue.py ./propagate.so > tail.log
 python diagnostics.py > diagnostics.log
 python figure.py > figure.svg
) &
s=$!
python certify.py |diff -u certify.log -
for d in triggers pivot records;do bash "$d/replay.sh" "$@"; done
wait "$s"
for f in scan.log events.csv path.csv tail.log diagnostics.log figure.svg;do
  diff -q "$f" "$scratch/$f"
done
echo "Verified 15 coupled trajectories, two late integrations, bounds, perturbations, baryon and force diagnostics"
wait "$o"
wait "$p"
cat "$scratch/overlap" "$scratch/pressure"
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0248 replay passed ${1:-including Lean}"
