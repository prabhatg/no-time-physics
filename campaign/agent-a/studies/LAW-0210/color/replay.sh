#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 mirror.sha256
lean Color.lean |diff -u lean.log -
for p in check mirror running flood;do python "$p.py"|diff -u "$p.log" -;done
echo 'Verified mirror nonresonance checks, color running and local classical transport'
