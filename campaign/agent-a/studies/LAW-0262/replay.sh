#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c *.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py "$d/"
mkdir "$d/heat"
cp heat/heat.log "$d/heat/"
pids=()
for f in gauge split sensitivity interval jointscan stress;do
    (cd "$d" && python "$f.py" >"$f.log") &
    pids+=("$!")
done
for group in return trace dark heat density force scale rival;do
    bash "$group/replay.sh" "$@" >"$d/$group.out" &
    pids+=("$!")
done
if [[ ${1:-} == --skip-lean ]];then
    echo 'Partial replay, Lean compilation skipped.'
else
    : "${MATHLIB_ROOT:?built Mathlib 4.19 required}"
    lean --version
    bash proof.sh |diff -u Projection.log -
fi
for p in "${pids[@]}";do wait "$p";done
cat "$d"/*.out
(cd "$d" && python constraints.py >constraints.log)
(cd "$d" && python card.py)
cmp card.pdf "$d/card.pdf"
for f in *.log *.tsv;do
    if [[ $f != Projection.log ]];then diff -q "$f" "$d/$f";fi
done
test "$(grep -h axioms *.log */*.log |wc -l)" -eq 102
test "$(grep -h " unsat$" *.log */*.log |wc -l)" -eq 55
test "$(grep -h " sat$" *.log */*.log |wc -l)" -eq 32
if grep -E 'warning:|error:|sorryAx' *.log */*.log;then exit 1;fi
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0262 replay passed ${1:-including Lean}"
