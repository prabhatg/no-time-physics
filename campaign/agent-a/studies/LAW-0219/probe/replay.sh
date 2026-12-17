#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extension.sha256 links.sha256
lean Flux.lean |diff -u Flux.log -
python check.py |diff -u check.log -
python links.py |diff -u links.log -
echo 'Verified closed current, area moments, aperture bounds held-field contrast, fluctuating links and charged rotor'
