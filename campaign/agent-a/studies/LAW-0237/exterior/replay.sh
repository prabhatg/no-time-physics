#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 added.sha256
sha256sum --quiet -c profile.sha256
python shell.py --profile |diff -u profile.log -
for f in tilt shell;do python "$f.py" |diff -u "$f.log" -;done
echo 'Verified tilted tide signs and finite non-unit lapse shell with independent radial comparison'
