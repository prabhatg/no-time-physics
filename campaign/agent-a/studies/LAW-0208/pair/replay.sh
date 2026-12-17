#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c --quiet freeze.sha256
bash ps/replay.sh
lean Bound.lean | diff -u lean.log -
python formal.py | diff -u formal.log -
python bright.py | diff -u bright.log -
python screen.py | diff -u screen.log -
jobs=()
for item in '10 20 1' '10 36 1' '10 20 0' '6 20 1'; do
  set -- $item
  (python generate.py "$@" | diff -u "h$1-$2-$3.log" - ) &
  jobs+=("$!")
done
for item in '10 screen' '6 screen' '10 tree'; do
  set -- $item
  (python transfer.py "$@" | diff -u "$2$1.log" - ) &
  jobs+=("$!")
done
for p in "${jobs[@]}";do wait "$p";done
echo 'Verified screened finite pair tests'
