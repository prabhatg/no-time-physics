#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH="$(realpath ..)"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=$PWD
(cd "$tmp"; python -B "$src/data.py")
cmp "$tmp/responses.dat" responses.dat
cmp "$tmp/calibration.dat" calibration.dat
echo 'Common Maxwell records match'
