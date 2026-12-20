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
for name in vector static gate pole instability causal gates instrument phase material preferred; do
  python "$name.py" > "$tmp/$name"
  case "$name" in
    gates|pole|static|gate|instability|preferred) diff -u "$name.log" "$tmp/$name"; echo exact "$name.log" ;;
    *) python compare.py "$name.log" "$tmp/$name" ;;
  esac
done
cp figure.py preferred.log "$tmp/"
(cd "$tmp" && python figure.py)
cmp preferred.svg "$tmp/preferred.svg"
echo exact preferred.svg
echo 'LAW-0370 replay passed'
