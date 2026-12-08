#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
git clone -q -b protocol protocol.bundle "$scratch/inputs"
test "$(git -C "$scratch/inputs" rev-parse HEAD)" = "$(cat protocol.commit)"
cmp inputs.json "$scratch/inputs/inputs.json"
cmp protocol.md "$scratch/inputs/protocol.md"
python3 run.py "$scratch/measured.csv"
python3 - "$scratch/measured.csv" <<'PY'
import csv, math, sys
def read(path):
    with open(path) as f: return list(csv.DictReader(f))
saved, replay = read("observations.csv"), read(sys.argv[1])
assert len(saved) == len(replay) == 18
for a,b in zip(saved,replay):
    assert a.keys() == b.keys() and a["model"] == b["model"]
    for k in a.keys()-{"model"}:
        if a[k] or b[k]:
            assert a[k] and b[k] and math.isclose(float(a[k]),float(b[k]),rel_tol=2e-7,abs_tol=2e-8)
PY
