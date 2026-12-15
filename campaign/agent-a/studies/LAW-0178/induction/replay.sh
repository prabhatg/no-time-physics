#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c freeze.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
OPENBLAS_NUM_THREADS=1 python audit.py > "$d/audit.log"
lean Bounds.lean > "$d/lean.log"
diff -u audit.log "$d/audit.log"
diff -u lean.log "$d/lean.log"
echo 'induction replay passed'
