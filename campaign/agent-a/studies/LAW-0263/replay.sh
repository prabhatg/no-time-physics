#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c *.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py *.cpp build.sh "$d"
mkdir "$d/return"
cp return/results.log "$d/return/"
pids=()
for sub in return prep proton sky; do
    bash "$sub/replay.sh" >"$d/$sub.out" &
    pids+=("$!")
done
(cd "$d"; bash build.sh; python heat.py >heat.log) &
pids+=("$!")
(cd "$d"; g++ -std=c++17 -O3 -ffp-contract=off pulse.cpp -o pulse; ./pulse >pulse.log 2>pairs.log; python figure.py >figure.log) &
pids+=("$!")
(cd "$d"; for k in match odd constraints running;do python "$k.py" >"$k.log"; done) &
pids+=("$!")
if [[ ${1:-} != --skip-lean ]]; then
    lean --version
    bash proof.sh |diff -u Response.log -
else
    echo 'Partial replay checks the saved proof log only.'
fi
for pid in "${pids[@]}";do wait "$pid";done
cat "$d"/*.out
for k in pulse pairs figure heat running odd match constraints; do diff -u "$k.log" "$d/$k.log";done
cmp return.svg "$d/return.svg"
test "$(grep -c 'depends on axioms' Response.log)" -eq 26
if grep -E 'sorryAx|warning:|error:' Response.log;then exit 1;fi
test "$(grep -hE ' (sat|unsat)$' constraints.log sky/sky.log|wc -l)" -eq 48
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0263 replay passed ${1:-including Lean}"
