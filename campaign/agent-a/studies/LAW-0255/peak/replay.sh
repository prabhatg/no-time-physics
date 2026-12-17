#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extra.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp peak.py radial.cpp check.py "$d"
(
cd "$d"
g++ -O3 -std=c++17 -fPIC -shared -ffp-contract=off radial.cpp -o ./radial.so
python peak.py ./radial.so >peak.log
python check.py >check.log
)
for f in history.csv peak.log check.log;do diff -q "$f" "$d/$f";done
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Peak.lean |diff -u Peak.log -
 echo 'peak Lean 9 ok'
fi
echo 'peak densities, evolution, Z3, Arb pass'
