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
  grep "^'L409\." "$tmp/raw" > "$tmp/lean"
  diff -u Work.log "$tmp/lean"
  if grep -q 'sorryAx' "$tmp/lean"; then exit 1; fi
  echo "Lean passed with $(wc -l < Work.log) declarations"
fi
cp *.py inputs.tsv inputs.json history.tsv "$tmp/"
(
 cd "$tmp"
 for p in coeff408 flavor408 history bound409 gate test audit409 bounds rival; do
    python "$p.py" > "$p.log"
    echo "ran $p"
 done
 python figure.py
)
for p in coeff408 flavor408 history bound409 gate test audit409 bounds rival; do
 if [[ $p == history || $p == gate || $p == test || $p == rival ]]; then python compare.py "$p.log" "$tmp/$p.log"; else diff -u "$p.log" "$tmp/$p.log"; fi
 echo "matched $p.log"
done
diff -u results.svg "$tmp/results.svg"
echo "matched results.svg"
