#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b protocol protocol.bundle "$tmp/protocol"
test "$(git -C "$tmp/protocol" rev-parse HEAD)" = "$(cat protocol.commit)"
cmp "$tmp/protocol/protocol.md" protocol.md
python3 run.py "$tmp/readings.csv"
python3 - "$tmp/readings.csv" <<'PY'
import csv, math, sys
def rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))
left, right = rows("observations.csv"), rows(sys.argv[1])
assert len(left) == len(right) == 20
for a, b in zip(left, right):
    assert a.keys() == b.keys() and a["material"] == b["material"]
    for k in a.keys() - {"material"}:
        assert math.isclose(float(a[k]), float(b[k]), rel_tol=1e-8, abs_tol=1e-9), k
PY
