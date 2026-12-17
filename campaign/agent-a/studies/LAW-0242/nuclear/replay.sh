#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 budget.sha256 ep.sha256
python third.py | diff -u third.log -
python ep.py | diff -u ep.log -
python - <<'PY'
from pathlib import Path
import math, subprocess, sys
a=Path("tidal.log").read_text().split()
b=subprocess.check_output([sys.executable,"tidal.py"],text=True).split()
assert len(a)==len(b)
for x,y in zip(a,b):
    if x!=y:
        assert math.isclose(float(x),float(y),rel_tol=2e-6), (x,y)
PY
if [[ "${1:-}" != '--skip-lean' ]]; then
  : "${MATHLIB_ROOT:?initialize Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
  lean -j2 Tidal.lean | diff -u Tidal.log -
fi
test "$(grep -c 'depends on axioms' Tidal.log)" -eq 5
if grep -E 'sorryAx|error:|warning:' Tidal.log; then exit 1; fi
echo 'Verified third-energy, tidal and universal charge checks'
