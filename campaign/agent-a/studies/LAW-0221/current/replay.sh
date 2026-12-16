#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extra.sha256
lean Cut.lean |diff -u Cut.log -
python check.py |diff -u check.log -
echo 'Verified transverse current, finite apertures, magnetic stress sum rule and invisible perturbation'
