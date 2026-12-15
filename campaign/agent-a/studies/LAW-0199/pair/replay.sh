#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum -c freeze.sha256
sha256sum -c fine.sha256
lean Star.lean |diff -u lean.log -
python guards.py|diff -u z3.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
bash fine.sh "$d" >"$d/fresh" &
finejob=$!
bash bath.sh "$d" |diff -u bath.log -
python poles.py "$d" |diff -u levels.csv -
python score.py|diff -u scores.csv -
bash width.sh "$d" |diff -u width.log -
python poles.py "$d" width |diff -u width.csv -
python score.py width |diff -u wscores.csv -
wait "$finejob"
diff -u fine.log "$d/fresh"
python poles.py "$d" fine |diff -u fine.csv -
python score.py fine |diff -u fscores.csv -
python small.py|diff -u small.log -
sed -i '1s/20000000000/19900000000/' "$d/c8"
if python poles.py "$d" >"$d/out" 2>"$d/expected"; then exit 1;fi
grep -q AssertionError "$d/expected"
echo 'Verified 88 energy brackets and rejected altered threshold. Small-volume full columns confirmed.'
python fit.py |diff -u fit.log -
