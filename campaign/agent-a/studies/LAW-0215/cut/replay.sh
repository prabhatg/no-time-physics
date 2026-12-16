#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256 phase.sha256
lean Lip.lean |diff -u Lip.log -
for f in principal extra phase;do python "$f.py" |diff -u "$f.log" -;done
echo 'Verified integrated spectral sign, nonreal link poles, contour bounds and compensation threshold'
