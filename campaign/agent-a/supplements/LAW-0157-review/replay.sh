#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
for name in rival shape_ind direct dtune; do
    python "$name.py" | diff -u "$name.log" -
    echo "VERIFIED $name"
done
