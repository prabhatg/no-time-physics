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
  grep "^'L399\." "$tmp/raw" > "$tmp/lean"
  diff -u Work.log "$tmp/lean"
  if grep -q 'sorryAx' "$tmp/lean"; then exit 1; fi
  echo "Lean passed with $(wc -l < Work.log) declarations"
fi
cp *.py *.txt *.cpp "$tmp/"
(
 cd "$tmp"
 g++ -O3 -shared -fPIC -std=c++17 ionwalsh.cpp -o ionwalsh.so
 # Independent jobs. Bound peak memory by grouping two DMRG runs sequentially.
 (python ions.py >ions.log && python matched.py >matched.log) & a=$!
 (python real.py >real.log && python sym.py >sym.log) & b=$!
 for p in counts gauge cmb mass lab orient; do python "$p.py" > "$p.log"; done
 wait "$a"
 wait "$b"
 python figure.py
)
for p in counts gauge cmb mass lab orient ions matched real sym; do
 f=$p.log
 if diff -q "$f" "$tmp/$f" > /dev/null; then echo "matched $f"
 else python compare.py "$f" "$tmp/$f"
 fi
done
diff -u results.svg "$tmp/results.svg"
echo "matched results.svg"
