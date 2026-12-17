#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 added.sha256
for model in algebra envelope corner ratio;do
    python "$model.py" | diff -u "$model.log" -
done
echo "Verified radiation curvature ceiling across mixtures and finite-ratio gradient control"
