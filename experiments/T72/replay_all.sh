#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash replay.sh
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
PYTHONDONTWRITEBYTECODE=1 python3 criterion.py "$temp/criterion.csv"
python3 compare_csv.py convergence.csv "$temp/criterion.csv"
