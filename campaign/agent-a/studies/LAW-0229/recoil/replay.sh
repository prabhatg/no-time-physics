#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extra.sha256
python check.py | diff -u check.log -
echo 'Verified recoil, quadrupole, aperture and loss checks'
