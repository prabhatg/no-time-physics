#!/bin/sh
set -eu
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1
python3 "$here/replay.py"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 "$here/certificate/certify.py" --routes "$here/locked.csv" --out "$work"
for name in bounds boxes center_jacobian contraction distance marginal; do
    cmp "$here/certificate/$name.csv" "$work/$name.csv"
done
