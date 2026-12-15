#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
here=$PWD
lean Charge.lean |diff -u lean.log -
python tests.py |diff -u tests.log -
cd "$d"
python "$here/audit.py" |diff -u "$here/audit.log" -
cmp transient.tsv "$here/transient.tsv"
echo "Single-ring and microscopic projection checks reproduced"
