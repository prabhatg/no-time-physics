#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python - <<'PY'
import hashlib,json
from pathlib import Path
for p,v in json.loads(Path("locks.json").read_text()).items():
 assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==v,p
PY
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python forecast.py --out "$d"
python run.py --reference "$d" --out "$d"
for p in "$d"/*.csv; do cmp "$p" "$(basename "$p")"; done
cmp "$d/figure.svg" figure.svg
