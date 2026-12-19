#!/usr/bin/env bash
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
run_count () {
  for j in 0 1 2; do
    echo "Running n=$1 j=$j" >&2
    python uv.py "$1" "$j" > "$d/$1-$j"
  done
}
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
run_count 2000 &
large=$!
run_count 500
run_count 1000
wait "$large"
cat "$d"/{500,1000,2000}-{0,1,2}
