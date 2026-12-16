#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 follow.sha256 physical.sha256
( python cut.py exact |diff -u cut.log - ) & cut=$!
( python cut.py coarse |diff -u coarse.log -
  python cut.py mapped |diff -u mapped.log - ) & control=$!
lean Strip.lean |diff -u Strip.log -
for f in tensor cert loop radial; do python "$f.py"|diff -u "$f.log" -;done
wait "$cut"
wait "$control"
echo 'Verified covariant forward amplitudes, optical tests, continuum strip and Coulomb pole controls'
