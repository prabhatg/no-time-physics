#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 added.sha256
for f in check scan; do python "$f.py" |diff -u "$f.log" -;done
echo 'Verified p scan of leaf and hub histories, calibrated Fisher and synthetic hub evidence'
