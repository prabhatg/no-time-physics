#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 inputs.sha256
lean Thermal.lean |diff -u Thermal.log -
python check.py |diff -u check.log -
echo 'Verified reciprocal port, thermal derivative, annihilation, inversions and two-epoch controls'
sha256sum --quiet -c moment.sha256
lean Mellin.lean |diff -u Mellin.log -
python moment.py |diff -u moment.log -
echo 'Verified thermal pressure reduction and tail bounds'
