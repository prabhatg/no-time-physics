#!/bin/bash
set -eu
out=$1
pids=()
for tag in 2401 2411 3401 3411 2601 2611;do
 python -B wilson.py "$out" "$tag" > "$out/$tag.fields" &
 pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
(cd "$out"; sha256sum *.fields)
