#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 null.sha256
lean Palm.lean |diff -u lean.log -
python witness.py |diff -u witness.log -
echo 'Verified Palm bounds, preferred-frame lag, spatial mismatch and integer null Gram control'
