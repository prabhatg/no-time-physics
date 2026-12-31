#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum -c MANIFEST.sha256
python3 -B --version
python3 -B checks.py --version
python3 -B -c 'import scipy,numpy; print("SciPy",scipy.__version__); print("NumPy",numpy.__version__)'
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
for s in checks; do
  python3 -B "$s.py" > "$temp/$s.log"
  diff -u "$s.log" "$temp/$s.log"
done
for s in axis charge clock control escape flux response running; do
  python3 -B "$s.py" > "$temp/$s.log"
  python3 -B - "$s.log" "$temp/$s.log" <<'PY'
import sys,math
for i,(a,b) in enumerate(zip(open(sys.argv[1]),open(sys.argv[2]),strict=True)):
    for u,v in zip(a.split(),b.split(),strict=True):
        if u!=v:
            tol=0
            assert math.isclose(float(u),float(v),rel_tol=2e-7,abs_tol=tol),(i,u,v)
PY
done
cp figure.py "$temp/"
(cd "$temp" && python3 -B figure.py)
cmp test.svg "$temp/test.svg"
echo "Nine logs and SVG reproduced"
if [[ "${1:-}" = "--skip-lean" ]]; then
  echo "Lean omitted in this run. See Work.log and linked Lean run."
else
  lean Work.lean > "$temp/full"
  grep "^.L505\." "$temp/full" > "$temp/proof"
  if grep -q sorryAx "$temp/full"; then exit 1; fi
  diff -u Work.log "$temp/proof"
  echo "25 declarations verified"
fi
