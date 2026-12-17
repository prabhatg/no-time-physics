#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash verify.sh "$@"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
export TMPDIR="$out"
cp -r response long "$out/"
(cd "$out/long";bash go.sh)
for tag in third bigger;do cmp long/$tag.data "$out/long/$tag.data";done
echo 'Both new trajectories regenerated and matched'
