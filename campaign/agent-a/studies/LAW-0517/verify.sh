#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c MANIFEST.sha256
python3 -B --version
python3 -B checks.py --version
python3 -B -c 'import numpy,scipy;print(numpy.__version__,scipy.__version__)'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.txt *.json "$tmp/"
(cd "$tmp" && python3 -B checks.py --queries > checks.smt2)
cmp checks.smt2 "$tmp/checks.smt2"
for s in checks geometry lab physical_check acoustic_review ruler_review; do
  (cd "$tmp" && python3 -B "$s.py" > "$s.log")
  python3 -B - "$s.log" "$tmp/$s.log" <<'PY'
import sys, math
for i,(a,b) in enumerate(zip(open(sys.argv[1]),open(sys.argv[2]),strict=True)):
    for x,y in zip(a.split(),b.split(),strict=True):
        if x!=y: assert math.isclose(float(x),float(y),abs_tol=1.e-9,rel_tol=1.e-6),(i,x,y)
PY
  echo "$s.log reproduced"
done
(cd "$tmp" && python3 -B figure.py)
cmp test.svg "$tmp/test.svg"
echo "Figure reproduced"
if [[ "${1:-}" = "--skip-lean" ]]; then
  echo "Lean checked separately. See Work.log and run linked from report."
else
  lean Work.lean > "$tmp/lean"
  if grep -q sorryAx "$tmp/lean"; then exit 1; fi
  grep "^'L517" "$tmp/lean" | diff Work.log -
  echo "11 declarations verified"
fi
