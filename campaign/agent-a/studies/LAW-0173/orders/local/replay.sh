#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp test.py "$tmp/"
(cd "$tmp" && python3 test.py >test.log)
diff -u test.log "$tmp/test.log"
diff -u ranks.dat "$tmp/ranks.dat"
echo 'VERIFIED padded edge state, 56 fixed marks at five sizes and triangular trace checks'
