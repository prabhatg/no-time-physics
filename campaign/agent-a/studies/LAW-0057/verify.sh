#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
python replay.py "$tmp/results.json"
python post_score.py > "$tmp/post-score.json"
python - "$tmp" <<'PY'
import json
import sys
from math import isclose
from pathlib import Path

def compare(saved, fresh):
    if type(saved) in (int, float) and type(fresh) in (int, float):
        assert isclose(saved, fresh, rel_tol=0, abs_tol=1e-12), (saved, fresh)
    elif isinstance(saved, list) and isinstance(fresh, list):
        assert len(saved) == len(fresh)
        for a, b in zip(saved, fresh):
            compare(a, b)
    elif isinstance(saved, dict) and isinstance(fresh, dict):
        assert saved.keys() == fresh.keys()
        for key in saved:
            compare(saved[key], fresh[key])
    else:
        assert saved == fresh, (saved, fresh)

for filename in ("results.json", "post-score.json"):
    compare(json.loads(Path(filename).read_text()), json.loads((Path(sys.argv[1]) / filename).read_text()))
print("Per-case and post-score replay agree within 1e-12")
PY
lean --version
lean ForceClock.lean
python check_z3.py
