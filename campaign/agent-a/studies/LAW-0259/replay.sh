#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 extension.sha256 exit.sha256 friction.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.cpp *.py build.sh "$d"
cp -r eos "$d/"
(
 cd "$d"
 bash build.sh
 python snapshot.py >snapshot.log
 python growth.py >growth.log
 python ledger.py >ledger.log
) & a=$!
(
 cd "$d"
 g++ -std=c++17 -O3 -ffp-contract=off fields.cpp -o fields
 python fields.py >fields.log
 python transport.py >transport.log
 python certify.py >certify.log
) & b=$!
bash one/replay.sh "$@" >"$d/one.out" & c=$!
if [[ "${1:-}" == --skip-lean ]];then
 echo 'Partial replay, Lean compilation skipped.'
else
 : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean --version
 lean -j2 Phase.lean |diff -u Phase.log -
fi
test "$(grep -h 'axioms' *.log */*.log |wc -l)" -eq 100
if grep -E 'warning:|error:|sorryAx' *.log */*.log;then exit 1;fi
test "$(grep -h ' unsat$' *.log */*.log|wc -l)" -eq 49
test "$(grep -h ' sat$' *.log */*.log|wc -l)" -eq 36
for name in rates pressure loops lab axion;do bash "$name/replay.sh" "$@";done
wait "$c"
cat "$d/one.out"
wait "$a"
wait "$b"
(cd "$d"; python figure.py >figure.svg)
for file in *.log *.dat figure.svg;do
 if [[ $file != Phase.log ]];then diff -q "$file" "$d/$file";fi
done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0259 replay passed ${1:-including Lean}"
