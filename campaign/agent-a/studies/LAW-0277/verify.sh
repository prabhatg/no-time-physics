#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 entropy/freeze.sha256
if [[ ${1:-} != --skip-lean ]];then bash proof.sh |diff -u Budget.log -;fi
test "$(grep -h 'depends on axioms' Budget.log */*.log |wc -l)" -eq 35
if grep -E 'sorryAx|lean:[0-9]+:[0-9]+: (warning|error)' Budget.log */*.log;then exit 1;fi
python gates.py |diff -u gates.log -
python plot.py |diff -u entropy.svg -
for folder in modes gauge optics records rolling operator entropycheck entropy;do bash "$folder/replay.sh" "$@";done
grep -hE ' (un)?sat$' *.log */*.log|awk '{print $NF}'|sort|uniq -c
