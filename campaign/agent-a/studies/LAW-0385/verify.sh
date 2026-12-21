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
  grep "^'L385\." "$tmp/raw" > "$tmp/lean"
  diff -u Work.log "$tmp/lean"
  if grep -q 'sorryAx' "$tmp/lean"; then exit 1; fi
  echo "Lean passed with $(wc -l < Work.log) declarations"
fi
export CONES="$tmp/cones.so"
g++ -std=c++17 -O3 -ffp-contract=off -shared -fPIC cones.cpp -o "$CONES"
cp *.py certificates.tsv force.tsv "$tmp/"
(
 cd "$tmp"
 for name in gates degree anchor locus385 measure check readers statistics force curved; do
    python "$name.py" > "$name.log"
 done
 python figure.py
)
for f in gates.log degree.log disks.tsv anchor.log locus385.log measure.log loop.tsv check.log readers.log trials.tsv stats.tsv statistics.log force.log curved.log results.svg; do
 diff -u "$f" "$tmp/$f"
 echo exact "$f"
done
echo 'LAW-0385 replay passed'
