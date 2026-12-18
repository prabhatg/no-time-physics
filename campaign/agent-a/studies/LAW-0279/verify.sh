#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 extension.sha256 temporal.sha256
test "$(grep -h 'depends on axioms' Sea.log */*.log |wc -l)" -eq 49
if grep -E 'sorryAx|lean:[0-9]+:[0-9]+: (warning|error)' Sea.log */*.log;then exit 1;fi
python loop.py |diff -u loop.log - &
grid=$!
python timekernel.py |diff -u timekernel.log - &
freq=$!
if [[ ${1:-} != --skip-lean ]];then bash proof.sh Sea |diff -u Sea.log -;fi
for f in sign table box;do python "$f.py" |diff -u "$f.log" -;done
python figure.py |diff -u coefficients.svg -
for folder in free gauge gravity records dark continuum;do bash "$folder/replay.sh" "$@";done
wait "$freq"
wait "$grid"
echo 'Full Bloch grids, direct position and temporal susceptibility passed'
grep -hE ' (un)?sat$' *.log */*.log|awk '{print $NF}'|sort|uniq -c
