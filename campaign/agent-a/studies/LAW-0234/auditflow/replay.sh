#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
for name in canonical proof gradient;do
    python "$name.py" | diff -u "$name.log" -
done
echo 'Verified canonical shear, long-wave exclusion and principal growth budget'
