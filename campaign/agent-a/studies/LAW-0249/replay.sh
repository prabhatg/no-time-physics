#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 extra.sha256
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
if [[ "${1:-}" == --skip-lean ]]; then
  echo "Partial replay, Lean compilation skipped."
else
  : "${MATHLIB_ROOT:?supply built Mathlib 4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean --version
  lean -j2 Current.lean | diff -u Current.log -
fi
test "$(grep -c axioms Current.log)" -eq 20
if grep -E 'warning:|error:|sorryAx' Current.log;then exit 1;fi
cp paired.py trial.py asymmetry.py drawing.py late.py flow.py heat.py *.csv "$scratch/"
g++ -O3 -fPIC -std=c++17 -shared propagate.cpp -o "$scratch/propagate.so"
(cd "$scratch"; python paired.py >paired.log; python late.py ./propagate.so >late.log) &
a=$!
(cd "$scratch"; python trial.py >trial.log) &
b=$!
(cd "$scratch"; python drawing.py >figure.svg; python asymmetry.py >asymmetry.log) &
c=$!
bash hot/replay.sh "$@" > "$scratch/hot" &
d=$!
python cert.py |diff -u cert.log -
for section in records anomaly sextic;do bash "$section/replay.sh" "$@";done
for pid in "$a" "$b" "$c" "$d";do wait "$pid";done
cat "$scratch/hot"
for f in paired.log events.log passage.csv late.log trial.log figure.svg asymmetry.log; do
  diff -q "$f" "$scratch/$f"
done
echo "Verified charge budget, ignition, 16 trajectories, two late runs, noise, asymmetry and plot"
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0249 replay passed ${1:-including Lean}"
