#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c *.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
pids=()
for sub in lattice charge cmb detectors drain logband pressure spectral visible;do
    bash "$sub/replay.sh" "$@" >"$d/$sub.out" &
    pids+=("$!")
done
(cd portability; python check.py) >"$d/parent.out" &
pids+=("$!")
python tests.py | diff -u tests.log -
if [[ ${1:-} != --skip-lean ]];then
    lean --version
    bash proof.sh | diff -u Nonlinear.log -
else
    echo 'Partial replay checks the saved Lean logs only.'
fi
for pid in "${pids[@]}";do wait "$pid";done
cat "$d"/*.out
test "$(grep -h 'depends on axioms' Nonlinear.log logband/Edges.log|wc -l)" -eq 19
if grep -E 'sorryAx|warning:|error:' Nonlinear.log logband/Edges.log;then exit 1;fi
test "$(grep -hE ' unsat$' tests.log */*.log|wc -l)" -eq 18
test "$(grep -hE ' sat$' tests.log */*.log|wc -l)" -eq 8
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0268 replay passed ${1:-including Lean}"
