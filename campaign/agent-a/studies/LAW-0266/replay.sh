#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c *.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py "$d/"
pids=()
for sub in bosons cmb cold dark fall frame frontier heat prior spectra;do
    bash "$sub/replay.sh" >"$d/$sub.out" &
    pids+=("$!")
done
(cd "$d"; for k in endpoint burst controls tests;do python "$k.py" >"$k.log";done; python draw.py) &
pids+=("$!")
if [[ ${1:-} != --skip-lean ]]; then
    lean --version
    bash proof.sh |diff -u Trace.log -
else
    echo 'Partial replay checks the saved proof log only.'
fi
for pid in "${pids[@]}";do wait "$pid";done
cat "$d"/*.out
for k in endpoint burst controls tests;do diff -u "$k.log" "$d/$k.log";done
cmp frontier.svg "$d/frontier.svg"
test "$(grep -c 'depends on axioms' Trace.log)" -eq 39
if grep -E 'sorryAx|warning:|error:' Trace.log;then exit 1;fi
test "$(grep -hE ' unsat$' tests.log */*.log|wc -l)" -eq 27
test "$(grep -hE ' sat$' tests.log */*.log|wc -l)" -eq 14
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0266 replay passed ${1:-including Lean}"
