#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 split.sha256 nonlinear.sha256 review.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py build.sh kernel.cpp "$d/"
cp -r spectrum entropy "$d/"
(cd "$d" && bash build.sh)
pids=()
for f in evolve split extra scan nonlinear soft controls;do
    (cd "$d" && python "$f.py" >"$f.log") &
    pids+=("$!")
done
for group in entropy angle single portal resonance spectrum;do
    bash "$group/replay.sh" "$@" >"$d/$group.out" &
    pids+=("$!")
done
if [[ ${1:-} == --skip-lean ]];then
    echo 'Partial replay, Lean compilation skipped.'
else
    : "${MATHLIB_ROOT:?built Mathlib 4.19 required}"
    lean --version
    bash proof.sh |diff -u Current.log -
fi
for p in "${pids[@]}"; do wait "$p";done
cat "$d"/*.out
(cd "$d" && python checks.py >checks.log && python figure.py >figure.svg)
for f in *.log *.dat figure.svg;do
    if [[ $f != Current.log ]];then diff -q "$f" "$d/$f";fi
done
test "$(grep -h axioms *.log */*.log |wc -l)" -eq 83
test "$(grep -h " unsat$" *.log */*.log |wc -l)" -eq 43
test "$(grep -h " sat$" *.log */*.log |wc -l)" -eq 23
if grep -E 'warning:|error:|sorryAx' *.log */*.log;then exit 1;fi
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0261 replay passed ${1:-including Lean}"
