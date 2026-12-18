#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 extension.sha256 repair.sha256
test "$(grep -h 'depends on axioms' *.log */*.log|wc -l)" -eq 38
if grep -E 'sorryAx|lean:[0-9]+:[0-9]+: (warning|error)' *.log */*.log; then exit 1; fi
python axis.py | diff -u axis.log - &
cert=$!
python kernel.py | python compare.py &
num=$!
python checks.py |diff -u checks.log -
python plot.py |diff -u tensor.svg -
if [[ ${1:-} != --skip-lean ]];then bash proof.sh Core |diff -u Core.log -;fi
for f in direct passive rivals records cone content;do bash "$f/replay.sh" "$@";done
wait "$num"
wait "$cert"
echo 'All projected kernels, transfer spectrum, activation and holdout passed'
grep -hE ' (un)?sat$' *.log */*.log|awk '{print $NF}'|sort|uniq -c
