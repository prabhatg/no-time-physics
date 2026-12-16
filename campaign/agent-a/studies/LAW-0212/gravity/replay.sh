#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extension.sha256 repair.sha256
lean Exchange.lean | diff -u lean.log -
for f in check switch six repair audit; do python "$f.py" |diff -u "$f.log" -; done
echo 'Verified paired gravity and causal coincidence with held-out waves and charge tests'
