#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 extension.sha256 modes.sha256 exchange.sha256 radial.sha256 hybrid.sha256 sign.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.cpp *.py build.sh "$d"
cp -r eos "$d/"
(
 cd "$d"
 bash build.sh
 python thermal.py
 python perturb.py
 python nonlinear.py
 python exchange.py >exchange.log
 python check.py >check.log
 python hybrid.py >hybrid.log
 python sign.py >sign.log
 python figure.py >figure.svg
) & a=$!
if [[ "${1:-}" == --skip-lean ]];then
 echo 'Partial replay, Lean compilation skipped.'
else
 : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean --version
 lean -j2 Anomaly.lean |diff -u Anomaly.log -
fi
test "$(grep -h 'axioms' *.log */*.log |wc -l)" -eq 121
if grep -E 'warning:|error:|sorryAx' *.log */*.log;then exit 1;fi
test "$(grep -h ' unsat$' *.log */*.log|wc -l)" -eq 49
test "$(grep -h ' sat$' *.log */*.log|wc -l)" -eq 32
for name in cp force threshold sensor wall pivot complex;do bash "$name/replay.sh" "$@";done
wait "$a"
for file in *.log figure.svg;do
 if [[ $file != Anomaly.log ]];then diff -q "$file" "$d/$file";fi
done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0258 replay passed ${1:-including Lean}"
