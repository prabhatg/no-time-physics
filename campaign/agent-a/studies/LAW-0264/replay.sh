#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c *.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py "$d"
pids=()
for sub in chain partner proton pulse texture thermal trace; do
    bash "$sub/replay.sh" >"$d/$sub.out" &
    pids+=("$!")
done
(cd "$d"; for k in bound kernel records charges window tests scale; do python "$k.py" >"$k.log"; done; python figure.py) &
pids+=("$!")
if [[ ${1:-} != --skip-lean ]]; then
    lean --version
    bash proof.sh |diff -u Bound.log -
else
    echo 'Partial replay checks the saved proof log only.'
fi
for pid in "${pids[@]}";do wait "$pid";done
cat "$d"/*.out
for k in bound kernel records charges window tests scale; do diff -u "$k.log" "$d/$k.log";done
cmp flavors.svg "$d/flavors.svg"
test "$(grep -c 'depends on axioms' Bound.log)" -eq 36
if grep -E 'sorryAx|warning:|error:' Bound.log;then exit 1;fi
test "$(grep -hE ' (sat|unsat)$' tests.log */*.log|wc -l)" -eq 44
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0264 replay passed ${1:-including Lean}"
