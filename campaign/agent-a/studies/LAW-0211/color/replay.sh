#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256 optical.sha256
lean Flux.lean | diff -u lean.log -
for f in formal group spectral score; do python "$f.py" | diff -u "$f.log" -;done
echo 'Verified dynamical finite color screening, neutral spin response and plaquette spectrum checks'
sha256sum --quiet -c beta.sha256
lean Embedding.lean | diff -u embedding.log -
python embed.py | diff -u embed.log -
echo 'Verified color beta counts, zero boundary and simple embedding obstruction'
