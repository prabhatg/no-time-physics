#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Box.lean |diff -u lean.log -
for f in guard tensor precision; do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified independent quartic vertex, triplet shape and para precision estimates'
