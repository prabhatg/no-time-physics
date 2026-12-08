#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 - <<'END'
import hashlib,json
from pathlib import Path
for path,sha in json.loads(Path('locks.json').read_text())['files'].items():
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==sha,path
END
python3 predict.py "$tmp"
cmp forecast.csv "$tmp/forecast.csv"
python3 measure.py "$tmp"
for f in observations.csv checks.csv figure.svg routes.csv joint_bins.csv probe_budget.csv;do cmp "$f" "$tmp/$f";done
