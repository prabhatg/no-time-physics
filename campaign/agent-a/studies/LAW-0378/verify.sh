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
  grep "^'L378\." "$tmp/raw" > "$tmp/lean"
  diff -u Work.log "$tmp/lean"
  if grep -q 'sorryAx' "$tmp/lean"; then exit 1; fi
  echo "Lean passed with $(wc -l < Work.log) declarations"
fi
flint_ver=$(python -c 'import flint;print(flint.__version__)')
for name in gates overlap bridge conserve heat ge mechanics thermal order optical; do
  python "$name.py" > "$tmp/$name"
  if cmp -s "$name.log" "$tmp/$name"; then
    echo exact "$name.log"
  elif [[ $flint_ver != 0.8.0 ]]; then
    python compare.py "$name.log" "$tmp/$name"
  else
    diff -u "$name.log" "$tmp/$name"
  fi
done
cp figure.py optical.log "$tmp/"
(cd "$tmp" && python figure.py)
cmp results.svg "$tmp/results.svg"
echo exact results.svg
echo 'LAW-0378 replay passed'
