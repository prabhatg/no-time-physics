#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extension.sha256
lean Color.lean |diff -u Color.log -
python check.py |diff -u check.log -
echo 'Verified noncommuting color connection, cone aperture, loops, scalar heat and trace sign'
