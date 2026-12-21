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
  grep "^'L390\." "$tmp/raw" > "$tmp/lean"
  diff -u Work.log "$tmp/lean"
  if grep -q 'sorryAx' "$tmp/lean"; then exit 1; fi
  echo "Lean passed with $(wc -l < Work.log) declarations"
fi
cp *.py lee.tsv desi_mean.txt desi_cov.txt "$tmp/"
(
 cd "$tmp"
 for name in gates network edge rival torque volume certify independent clock reader; do
   python "$name.py" >"$name.log"
 done
 python figure.py
)
for f in gates.log network.log edge.log rival.log torque.log volume.log certify.log independent.log clock.log reader.log results.svg; do
 diff -u "$f" "$tmp/$f"
 echo exact "$f"
done
echo 'LAW-0390 replay passed'
