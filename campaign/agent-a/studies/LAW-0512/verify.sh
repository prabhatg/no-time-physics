#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c MANIFEST.sha256
python3 -B --version
python3 -B checks.py --version
python3 -B -c 'import scipy,numpy,mpmath; print("mpmath",mpmath.__version__); print("SciPy",scipy.__version__); print("NumPy",numpy.__version__)'
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
cp *.py pixels.csv "$temp/"
(cd "$temp" && python3 -B checks.py --queries > checks.smt2)
cmp checks.smt2 "$temp/checks.smt2"
for s in checks ports loss graph pulse passive circuit sky; do
  (cd "$temp" && python3 -B "$s.py" > "$s.log")
  if [[ "$s" = checks ]]; then
    diff -u "$s.log" "$temp/$s.log"
  else
    python3 -B - "$s.log" "$temp/$s.log" <<'PY'
import sys,math
for i,(a,b) in enumerate(zip(open(sys.argv[1]),open(sys.argv[2]),strict=True)):
    for u,v in zip(a.split(),b.split(),strict=True):
        if u!=v:
            tol=3e-6 if sys.argv[1]=="pulse.log" else 1e-12
            assert math.isclose(float(u),float(v),rel_tol=4e-6,abs_tol=tol),(sys.argv[1],i,u,v)
PY
  fi
  echo "$s.log reproduced"
done
(cd "$temp" && python3 -B figure.py)
cmp test.svg "$temp/test.svg"
echo "Eight logs and SVG reproduced"
if [[ "${1:-}" = "--skip-lean" ]]; then
  echo "Lean omitted in this run. See Work.log and linked Lean run."
else
  lean Work.lean > "$temp/full"
  grep "^.L512\." "$temp/full" > "$temp/proof"
  if grep -q sorryAx "$temp/full"; then exit 1; fi
  diff -u Work.log "$temp/proof"
  echo "32 declarations verified"
fi
