#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
lean Lapse.lean | diff -u Lapse.log -
python checks.py | diff -u checks.log -
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for task in wave equal conditional; do
  python "$task.py" > "$work/$task.log"
  python - "$task.log" "$work/$task.log" <<'PY'
from math import isclose
import sys
a,b=[open(p).read().split() for p in sys.argv[1:]]
assert len(a)==len(b)
for x,y in zip(a,b):
    if x!=y:
        assert isclose(float(x),float(y),rel_tol=1e-7,abs_tol=1e-8),(x,y)
print(sys.argv[1],'passed')
PY
done
