#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
python --version
python -c 'import sympy,z3;print("SymPy",sympy.__version__,"Z3",z3.get_version_string())'
lean --version
g++ -dumpfullversion
here=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/"
cd "$tmp"
export PYTHONPATH="$PWD/inputs"
mode=${1:-full}
[[ "$mode" = full || "$mode" = certificate ]]
match() {
  local file=$1
  shift
  "$@" >"$file.new"
  diff -u "$here/$file" "$file.new"
  echo "$file matched"
}
build() {
  g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$1.cpp" -o "$1"
  match "$1.log" "./$1"
}
cmp mixed.dat boundary/mixed.dat
cmp inputs/ambient.py boundary/ambient.py
bash boundary/run.sh "$mode" & a=$!
(
 if [[ "$mode" = full ]]; then
    match charged/charged3.log python charged/charged3.py
    match charged/charged3-first.log python charged/charged3.py first
 fi
) & b=$!
(
 match strict/family149.log python strict/family149.py
 match strict/floor.log python strict/floor.py
 match strict/Floor.log lean strict/Floor.lean
 match strict/strict149.log python strict/strict149.py
 if [[ "$mode" = full ]]; then match inputs/reciprocal.log python inputs/reciprocal.py; fi
 match physics/phasepair.log python physics/phasepair.py
 match physics/kinetics.log python physics/kinetics.py
 match physics/Kinetics.axioms lean physics/Kinetics.lean
) & c=$!
if [[ "$mode" = full ]]; then
 python export.py
 bash shapes.sh & h=$!
 (python data148.py >/dev/null; build tensors) & r=$!
 python projection.py >/dev/null
 build response
 python fast.py >/dev/null
 build full
 wait "$h"
 wait "$r"
else
 match sense_check.log python sense_check.py
fi
wait "$a"
bash boundary/extension.sh "$mode"
wait "$b"
wait "$c"
match reduced.log python reduced.py
match Joint.log lean Joint.lean
match solver.log python solver.py
echo "LAW-0149 $mode matched"
