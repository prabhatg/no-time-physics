#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extra.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py wave.cpp "$d/"
(
 cd "$d"
 python advance.py
 g++ -Wall -O3 -ffp-contract=off -march=x86-64-v3 -std=c++17 -fPIC -shared wave.cpp -o wave.so
 python run.py >score.log
 python check.py >check.log
)
for f in advance.h score.log spectrum.log path.log check.log;do diff -q "$f" "$d/$f";done
head -7 score.log|diff -u baseline.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Source.lean |diff -u Source.log -
fi
test "$(grep -c axioms Source.log)" -eq 13
if grep -E 'warning:|error:|sorryAx' Source.log;then exit 1;fi
echo 'Verified retarded response, feedback and spectral checks'
