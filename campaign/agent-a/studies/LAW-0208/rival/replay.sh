#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c slope.sha256
lean Wide.lean | diff -u lean.log -
python guard.py |diff -u guard.log -
for mod in read bounds rivals; do
  python "$mod.py" | diff -u "$mod.log" -
done
(
 cd sharp
 sha256sum --quiet -c freeze.sha256
 lean Budget.lean | diff -u lean.log -
 python guard.py |diff -u guard.log -
 python close.py |diff -u close.log -
)
echo "Verified spacelike bounds, positive rivals, contact sensitivity and sharpened historical width"
