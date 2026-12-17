#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c design.sha256 selection.sha256 thermal.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
pids=()
for sub in coherence cosmology descent heavy ignition polar threshold transport; do
    bash "$sub/replay.sh" >"$d/$sub.out" &
    pids+=("$!")
done
for f in tests resolved opacity sky;do
    (python "$f.py"|diff -u "$f.log" -) &
    pids+=("$!")
done
if [[ ${1:-} != --skip-lean ]];then
    lean --version
    bash proof.sh |diff -u Selection.log -
else
    echo 'Verifying saved Lean log only'
fi
for pid in "${pids[@]}"; do wait "$pid";done
cat "$d"/*.out
test "$(grep -c 'depends on axioms' Selection.log)" -eq 18
if grep -E 'sorryAx|warning:|error:' Selection.log;then exit 1;fi
test "$(grep -hE ' unsat$' tests.log */*.log|wc -l)" -eq 22
test "$(grep -hE ' sat$' tests.log */*.log|wc -l)" -eq 11
echo 'Selection, pressure identities, thermal and momentum-dependent rates, comparisons and all 33 solver checks passed'
