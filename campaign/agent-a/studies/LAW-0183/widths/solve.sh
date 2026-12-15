#!/usr/bin/env bash
set -euo pipefail
out=$1
export OPENBLAS_NUM_THREADS=1
pids=()
for tag in 280 281 440 441 260 261 240 241; do
 python -B wilson.py "$out" "$tag" > "$out/$tag.fields" &
 pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
(cd "$out" && sha256sum *.fields)
