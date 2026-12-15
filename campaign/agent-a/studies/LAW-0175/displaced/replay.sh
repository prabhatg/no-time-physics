#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=$PWD
(cd "$tmp" && python "$src/test.py" >test.log)
diff -u test.log "$tmp/test.log"
cmp raw.dat "$tmp/raw.dat"
echo 'Displaced clocks and rulers reproduced'
