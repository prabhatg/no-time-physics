#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
python3 - <<'PY'
from pathlib import Path
import hashlib,json
for file,digest in json.loads(Path('locks.json').read_text())['files'].items():
    if hashlib.sha256(Path(file).read_bytes()).hexdigest()!=digest:
        raise SystemExit('Frozen file differs: '+file)
PY
python3 predict.py "$scratch"
cmp forecast.csv "$scratch/forecast.csv"
python3 observe.py "$scratch"
for product in observations.csv branch_stamps.csv checks.csv figure.svg; do cmp "$product" "$scratch/$product"; done
