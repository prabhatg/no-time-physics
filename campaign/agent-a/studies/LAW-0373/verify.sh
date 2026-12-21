#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c MANIFEST.sha256 --quiet
python -V
python -c 'import numpy, scipy, z3, flint;print(numpy.__version__,scipy.__version__,z3.get_version_string(),flint.__version__)'
if [[ ${1:-} != --skip-lean ]]; then
  lean --version
  lean Work.lean > "$tmp/lean" || { cat "$tmp/lean"; exit 1; }
  diff -u Work.log "$tmp/lean"
  echo "Lean passed with $(wc -l < Work.log) declarations"
fi
for name in ferm light tensor composite limits order recorder angular mirror moment window scale recoil shield gates; do
  python "$name.py" > "$tmp/$name"
  case "$name" in
    gates|recoil|shield|scale|mirror|angular|order|window) diff -u "$name.log" "$tmp/$name"; echo exact "$name.log" ;;
    *) python compare.py "$name.log" "$tmp/$name" ;;
  esac
done
cp figure.py window.log order.log "$tmp/"
(cd "$tmp" && python figure.py)
cmp results.svg "$tmp/results.svg"
echo exact results.svg
echo 'LAW-0373 replay passed'
