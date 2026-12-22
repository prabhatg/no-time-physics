#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c MANIFEST.sha256 --quiet
python -V
python -c 'import z3, flint, sympy;print(z3.get_version_string(),flint.__version__,sympy.__version__)'
if [[ ${1:-} != --skip-lean ]]; then
  lean --version
  lean Work.lean > "$tmp/raw" || { cat "$tmp/raw"; exit 1; }
  grep "^'L410\." "$tmp/raw" > "$tmp/lean"
  diff -u Work.log "$tmp/lean"
  if grep -q 'sorryAx' "$tmp/lean"; then exit 1; fi
  echo "Lean passed with $(wc -l < Work.log) declarations"
fi
cp *.py inputs.tsv fixed.txt free.txt repair.txt "$tmp/"
(
 cd "$tmp"
 for p in coeff408 bound410 bounds box portal refine corrected fit repair ind410 extra channels; do
    if [[ $p == ind410 ]]; then python "$p.py" repair.txt > "$p.log"; else python "$p.py" > "$p.log"; fi
    echo "ran $p"
 done
 python figure.py
)
for p in coeff408 bound410 bounds box portal refine corrected fit repair ind410 extra channels; do
 if [[ $p =~ ^(portal|refine|corrected|fit|repair|extra|channels)$ ]]; then python compare.py "$p.log" "$tmp/$p.log"; else diff -u "$p.log" "$tmp/$p.log"; fi
 echo "matched $p.log"
done
diff -u results.svg "$tmp/results.svg"
echo "matched results.svg"
