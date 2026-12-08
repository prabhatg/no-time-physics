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
python3 calibrate.py "$tmp"
cmp calibration.csv "$tmp/calibration.csv"
python3 predict.py "$tmp"
cmp forecast.csv "$tmp/forecast.csv"
python3 measure.py "$tmp"
for f in observations.csv checks.csv figure.svg channel.csv ledger.csv;do cmp "$f" "$tmp/$f";done
bash endpoint_control/replay.sh
