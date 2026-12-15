#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c freeze.sha256
lean_bin="${LEAN:-lean}"
if ! command -v "$lean_bin" >/dev/null; then lean_bin=/tmp/lean-4.19.0-linux/bin/lean; fi
tmpdir="$(mktemp -d)"
trap 'rm -rf "$tmpdir"' EXIT
"$lean_bin" Challenge.lean > "$tmpdir/lean.log"
python exact.py > "$tmpdir/exact.log"
python walk.py > "$tmpdir/walk.log"
for part in lean exact walk; do diff -u "$part.log" "$tmpdir/$part.log"; done
echo 'Spectral review matches all three logs'
