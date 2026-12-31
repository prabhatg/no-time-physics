#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
python3 -B --version
python3 -B checks.py --version
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
for s in checks mathcheck wavecheck burst clocks words palace bridge; do
  python3 -B "$s.py" > "$temp/$s.log"
  diff -u "$s.log" "$temp/$s.log"
done
python3 -B -c 'import numpy; print("NumPy", numpy.__version__)'
python3 -B sky.py > "$temp/sky.log"
python3 -B - "$temp/sky.log" <<'PY'
import sys,math
for i,(a,b) in enumerate(zip(open('sky.log'),open(sys.argv[1]),strict=True)):
    for u,v in zip(a.split(),b.split(),strict=True):
        if u!=v:
            assert math.isclose(float(u),float(v),rel_tol=1e-7,abs_tol=1e-8),(i,u,v)
PY
cp figure.py sky.log "$temp/"
(cd "$temp" && python3 -B figure.py)
cmp test.svg "$temp/test.svg"
echo "Nine logs and SVG reproduced"
if [[ "${1:-}" = "--skip-lean" ]]; then
  echo "Lean omitted in this run. See Work.log and linked Lean run."
else
  lean Work.lean > "$temp/full"
  grep "^.L503\." "$temp/full" > "$temp/proof"
  if grep -q sorryAx "$temp/full"; then exit 1; fi
  diff -u Work.log "$temp/proof"
  echo "39 declarations verified"
fi
