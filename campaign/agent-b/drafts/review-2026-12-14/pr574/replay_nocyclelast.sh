#!/usr/bin/env bash
set -euo pipefail
:
unset PYTHONPATH PYTHONOPTIMIZE
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c *.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py "$d/"
pids=()
for sub in angle charged exit gauge pair photon rival; do
    bash "$sub/replay.sh" >"$d/$sub.out" &
    pids+=("$!")
done
for k in pulse floquet cycle tests drude likelihood basis band; do
    (cd "$d"; python "$k.py" >"$k.log") &
    pids+=("$!")
done
(cd "$d"; python draw.py) &
pids+=("$!")
if [[ ${1:-} != --skip-lean ]];then
    lean --version
    for k in Release Integral Minmax; do
        (bash proof.sh "$k" | diff -u "$k.log" -) &
        pids+=("$!")
    done
else
    echo 'Partial replay checks the saved proof logs only.'
fi
for pid in "${pids[@]}";do wait "$pid";done
cat "$d"/*.out
for k in pulse floquet tests drude likelihood basis band;do diff -u "$k.log" "$d/$k.log";done; diff <(awk "{\$NF=\"\"; print}" cycle.log) <(awk "{\$NF=\"\"; print}" "$d/cycle.log") && echo "cycle.log matches except last column"
cmp resonance.svg "$d/resonance.svg"
test "$(grep -hc 'depends on axioms' Release.log Integral.log Minmax.log|awk '{s+=$1} END {print s}')" -eq 43
if grep -E 'sorryAx|warning:|error:' Release.log Integral.log Minmax.log;then exit 1;fi
test "$(grep -hE ' unsat$' tests.log */*.log|wc -l)" -eq 25
test "$(grep -hE ' sat$' tests.log */*.log|wc -l)" -eq 12
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0267 replay passed ${1:-including Lean}"
