#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
input="$(realpath "${1:-../charges.csv}")"
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT
python -B check.py "$input" "$out/supports.csv" >"$out/check.log"
lean Residual.lean >"$out/Residual.log"
diff -u check.log "$out/check.log"
diff -u Residual.log "$out/Residual.log"
diff -u supports.csv "$out/supports.csv"
