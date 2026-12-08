#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git clone -q --branch preregistration kinetic-freeze.bundle "$work/lock"
test "$(git -C "$work/lock" rev-parse HEAD)" = "$(cat forecast.commit)"
for source in inputs.json protocol.md; do cmp "$work/lock/$source" "$source"; done
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python kinetic.py --out "$work"
python check_replay.py "$work"
python plot.py "$work"
test -s "$work/figure.svg"
