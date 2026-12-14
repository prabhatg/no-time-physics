#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
cd "$(dirname "$0")"
sha256sum -c freeze.sha256
for f in stable onto wilson; do
  python -B "$f.py" | diff -u "$f.log" -
done
lean Physical.lean | diff -u Physical.log -
