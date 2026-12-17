#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 late.sha256
if [[ "${1:-}" == "--skip-lean" ]];then
 echo "PARTIAL replay. Skipping Lean compilation."
else
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean --version
 lean -j2 Bridge.lean | diff -u Bridge.log -
 echo "Verified Bridge"
fi
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
check_numeric() {
 for f in "$@"; do
  python "$f.py" | python numeric.py "$f.log"
  echo "Verified $f"
 done
}
check_numeric tanh fit >"$scratch/fit" &
fit_pid=$!
check_numeric adjoint pressure kinetic >"$scratch/pressure" &
pressure_pid=$!
check_numeric cover >"$scratch/cover" &
cover_pid=$!
bash exit/replay.sh "$@" >"$scratch/exit" &
exit_pid=$!
python B/smooth_b.py |diff -u B/dust.log -
python B/smooth2_b.py |diff -u B/trace.log -
echo "Verified both tables from B"
check_numeric bound contrast logic
for f in linear shape inflation portal arms;do bash "$f/replay.sh" "$@";done
wait "$fit_pid"
wait "$pressure_pid"
wait "$cover_pid"
wait "$exit_pid"
cat "$scratch"/{fit,pressure,cover,exit}
python figure.py |diff -u figure.svg -
test "$(grep -h 'axioms' *.log */*.log|wc -l)" -eq 40
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" -eq 18
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" -eq 12
echo "LAW-0247 replay passed ${1:-including Lean}"
