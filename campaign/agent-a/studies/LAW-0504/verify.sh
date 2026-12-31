#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum -c MANIFEST.sha256
python3 -B --version
python3 -B checks.py --version
python3 -B -c 'import numpy; print("NumPy",numpy.__version__)'
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
for s in checks beam pair scores; do
  python3 -B "$s.py" > "$temp/$s.log"
  diff -u "$s.log" "$temp/$s.log"
done
for s in lattice audit phase firas; do
  python3 -B "$s.py" > "$temp/$s.log"
  python3 -B - "$s.log" "$temp/$s.log" <<'PY'
import sys,math
for i,(a,b) in enumerate(zip(open(sys.argv[1]),open(sys.argv[2]),strict=True)):
    for u,v in zip(a.split(),b.split(),strict=True):
        if u!=v:
            tol=2e-7 if sys.argv[1]=='audit.log' else 2e-9 if sys.argv[1]=='lattice.log' else 0
            assert math.isclose(float(u),float(v),rel_tol=2e-7,abs_tol=tol),(i,u,v)
PY
done
cp figure.py "$temp/"
(cd "$temp" && python3 -B figure.py)
cmp test.svg "$temp/test.svg"
echo "Eight logs and SVG reproduced"
if [[ "${1:-}" = "--skip-lean" ]]; then
  echo "Lean omitted in this run. See Work.log and linked Lean run."
else
  lean Work.lean > "$temp/full"
  grep "^.L504\." "$temp/full" > "$temp/proof"
  if grep -q sorryAx "$temp/full"; then exit 1; fi
  diff -u Work.log "$temp/proof"
  echo "20 declarations verified"
fi
