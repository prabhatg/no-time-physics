#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Transfer.lean | diff -u lean.log -
for name in controls sea photon limit; do
  python "$name.py" | diff -u "$name.log" -
done
echo 'Verified canonical transfer challenge'
