#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
sha256sum -c freeze.sha256
sha256sum -c extension.sha256
ref="$PWD"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp replay.js Inference.lean formal.py "$d/"
cd "$d"
node replay.js
python - "$ref" <<'PY'
from pathlib import Path
import csv, math, sys
for src in sorted(Path(sys.argv[1]).glob("*.csv")):
    with src.open() as a, open(src.name) as b:
        for old,new in zip(csv.reader(a),csv.reader(b),strict=True):
            for x,y in zip(old,new,strict=True):
                if x!=y:
                    assert math.isclose(float(x),float(y),rel_tol=1e-10,
                        abs_tol=1e-7 if src.name=="rotation.csv" else 1e-9), (src.name,x,y)
    print(src.name,"OK")
PY
lean Inference.lean > lean.log
test "$(grep -c "^'" lean.log)" = 19
if grep -E 'sorryAx|error:|warning:' lean.log; then exit 1; fi
python formal.py > solver.log
z3 queries.smt2 > standalone.log
test "$(grep -c ' unsat$' solver.log)" = 22
test "$(grep -c ' sat$' solver.log)" = 4
awk '/ (un)?sat$/ {print $NF}' solver.log > expected.log
diff -u expected.log standalone.log
cat lean.log solver.log
