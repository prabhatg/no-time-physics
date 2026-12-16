#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
pids=()
for m in trial linear feed;do
 (python "$m.py" |diff -u "$m.csv" -) &
 pids+=("$!")
done
status=0
for p in "${pids[@]}";do wait "$p" || status=1;done
test "$status" = 0
echo "Verified full one-photon sector, source normalization, first order and recalculated P=1,2,3"
