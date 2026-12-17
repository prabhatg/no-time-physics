#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 explore.sha256
lean Mixture.lean |diff -u lean.log -
for f in probe more witness;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified scale-independent finite response separators and positive minimax rivals'
