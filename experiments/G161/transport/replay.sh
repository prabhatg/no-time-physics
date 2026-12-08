#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git clone -q --branch preregistration transport-freeze.bundle "$work/lock"
test "$(git -C "$work/lock" rev-parse HEAD)" = "$(cat forecast.commit)"
for source in protocol.md inputs.json; do cmp "$work/lock/$source" "$source"; done
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python transport.py --out "$work"
python compare.py "$work"
python plot.py "$work"
test -s "$work/figure.svg"
